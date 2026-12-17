"""Local fixtures only. No account or network access."""
import base64
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import github_access as access


class SharedAccessTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.docker = self.home / '.docker/config.json'
        self.gradle = self.home / '.gradle/gradle.properties'
        self.npm = self.home / '.npmrc'
        self.projects = self.home / 'private/token'
        for path in (self.docker, self.gradle, self.projects):
            path.parent.mkdir()
        self.docker.write_text(json.dumps({
            'auths': {'ghcr.io': {'auth': self.encoded('old')}, 'other': {'auth': 'untouched'}},
            'currentContext': 'default'}))
        self.gradle.write_bytes(b'gpr.user=fssrepository\r\ngpr.key = old\r\nother=old\r\n')
        self.npm.write_text('//npm.pkg.github.com/:_authToken=old\n//example.org/:_authToken=old\n')
        self.projects.write_text('old\n')
        self.paths = (self.docker, self.gradle, self.npm, self.projects)
        for path in self.paths:
            path.chmod(0o600)
        api = patch('github_access.urllib.request.urlopen')
        response = api.start().return_value.__enter__.return_value
        self.addCleanup(api.stop)
        self.headers = {'X-OAuth-Scopes': 'project, write:packages, delete:packages'}
        response.headers = self.headers
        response.read.return_value = json.dumps({'data': {'viewer': {
            'id': 'account', 'login': access.ACCOUNT, 'projectV2': {'id': 'board'}}}}).encode()

    def encoded(self, token):
        return base64.b64encode(f'{access.ACCOUNT}:{token}'.encode()).decode()

    def rotate(self):
        with patch('github_access.sys.stdin.isatty', return_value=True), \
             patch('github_access.getpass.getpass', return_value='replacement'):
            access.synchronize(self.home, self.projects, 'prompt')

    def test_rotate_preserves_unrelated_entries_and_newlines(self):
        self.rotate()
        access.synchronize(self.home, self.projects, 'check')
        config = json.loads(self.docker.read_text())
        self.assertEqual(config['auths']['ghcr.io']['auth'], self.encoded('replacement'))
        self.assertEqual(config['auths']['other']['auth'], 'untouched')
        self.assertEqual(config['currentContext'], 'default')
        self.assertEqual(self.gradle.read_bytes(), b'gpr.user=fssrepository\r\ngpr.key = replacement\r\nother=old\r\n')
        self.assertIn('//example.org/:_authToken=old', self.npm.read_text())
        self.assertEqual(self.projects.read_text(), 'replacement\n')
        for path in self.paths:
            self.assertEqual(path.stat().st_mode & 0o777, 0o600)

    def test_read_only_and_resync(self):
        self.projects.write_text('stale\n')
        with self.assertRaisesRegex(ValueError, 'Projects'):
            access.synchronize(self.home, self.projects, 'check')
        self.assertEqual(self.projects.read_text(), 'stale\n')
        access.synchronize(self.home, self.projects, 'docker')
        access.synchronize(self.home, self.projects, 'check')

    def test_failed_third_write_restores_first_two(self):
        before = [p.read_bytes() for p in self.paths]
        replace = access.os.replace
        def fail_third(source, dest):
            if dest == self.npm:
                raise OSError('fixture')
            replace(source, dest)
        with patch.object(access.os, 'replace', side_effect=fail_third), self.assertRaises(OSError):
            self.rotate()
        self.assertEqual([p.read_bytes() for p in self.paths], before)
        self.assertEqual(list(self.home.rglob('.github-access-*')), [])

    def test_wrong_scopes_or_external_store_fail_before_writing(self):
        self.headers['X-OAuth-Scopes'] = 'read:project, write:packages'
        with patch.object(access, 'replace_private') as write:
            with self.assertRaisesRegex(ValueError, 'project'):
                self.rotate()
            self.docker.write_text('{"credsStore":"secretservice"}')
            with self.assertRaisesRegex(ValueError, 'Docker'):
                self.rotate()
            write.assert_not_called()


if __name__ == '__main__':
    unittest.main()
