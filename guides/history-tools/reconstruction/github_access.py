#!/usr/bin/env python3
"""Check or rotate the shared MyScoutee GitHub Packages and Projects PAT."""
import argparse
import base64
import fcntl
import getpass
import json
import os
from pathlib import Path
import re
import stat
import sys
import tempfile
import urllib.error
import urllib.request
import warnings

from github_api import project_token_path


ACCOUNT = 'fssrepository'
NPM_KEY = '//npm.pkg.github.com/:_authToken'
SCOPES = {'project', 'write:packages', 'delete:packages'}


def verify(token):
    if not re.fullmatch(r'[A-Za-z0-9_]+', token):
        raise ValueError('A token formátuma hibás.')
    request = urllib.request.Request(
        'https://api.github.com/graphql',
        headers={'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'},
        data=json.dumps({'query': '{viewer{login id projectV2(number:2){id title}}}'}).encode())
    with urllib.request.urlopen(request, timeout=25) as response:
        scopes = {s.strip() for s in response.headers.get('X-OAuth-Scopes', '').split(',')}
        result = json.load(response)
    if SCOPES - scopes:
        raise ValueError('Hiányzó jogosultságok – ' + ', '.join(sorted(SCOPES - scopes)))
    viewer = (result.get('data') or {}).get('viewer') or {}
    if result.get('errors') or viewer.get('login') != ACCOUNT or not viewer.get('projectV2'):
        raise ValueError('Ellenőrizd az fssrepository fiókot és a MyScoutee táblához való hozzáférést.')
    return dict(state='ready', login=viewer['login'], owner_id=viewer['id'], scopes=sorted(scopes))


def setting(text, key):
    matches = list(re.finditer(r'^[ \t]*' + re.escape(key) + r'[ \t]*=[ \t]*([^\r\n]*)', text, re.M))
    if len(matches) != 1:
        raise ValueError(f'Pontosan egy {key} beállítás szükséges.')
    return matches[0]


def update_setting(text, key, value):
    start, end = setting(text, key).span(1)
    return text[:start] + value + text[end:]


def private_read(path):
    if path.is_symlink():
        raise ValueError(f'Szimbolikus link helyett helyi fájl szükséges – {path}')
    if not path.exists():
        return None
    info = path.stat()
    if not stat.S_ISREG(info.st_mode) or info.st_uid != os.getuid() or info.st_nlink != 1:
        raise ValueError(f'Nem saját, önálló fájl – {path}')
    return path.read_bytes()


def replace_private(path, value):
    if value is None:
        path.unlink()
        return
    fd, temporary = tempfile.mkstemp(dir=path.parent, prefix='.github-access-')
    try:
        with os.fdopen(fd, 'wb') as stream:
            stream.write(value)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temporary, path)
    finally:
        Path(temporary).unlink(missing_ok=True)


def apply_changes(original, desired):
    changed = []
    try:
        for path, data in desired.items():
            previous = original[path]
            if private_read(path) != previous:
                raise RuntimeError(f'Közben megváltozott a fájl – {path}')
            if previous == data and stat.S_IMODE(path.stat().st_mode) == 0o600:
                continue
            replace_private(path, data)
            changed.append(path)
        if any(private_read(path) != data for path, data in desired.items()):
            raise RuntimeError('A visszaolvasott beállítás eltér a megadottól.')
    except BaseException:
        conflicts = []
        for path in reversed(changed):
            try:
                if private_read(path) != desired[path]:
                    conflicts.append(path)
                else:
                    replace_private(path, original[path])
            except (OSError, ValueError):
                conflicts.append(path)
        if conflicts:
            raise RuntimeError('Sikertelen visszaállítás – ' + ', '.join(map(str, conflicts))) from None
        raise


def synchronize(home, projects, mode):
    docker = home / '.docker/config.json'
    gradle = home / '.gradle/gradle.properties'
    npm = home / '.npmrc'
    status = projects.with_name('auth-status.json')
    paths = (docker, gradle, npm, projects, status)
    if len(set(p.resolve() for p in paths)) != len(paths):
        raise ValueError('Az elérési utak átfedik egymást.')
    original = {p: private_read(p) for p in paths}
    if any(original[p] is None for p in (docker, gradle, npm)):
        raise ValueError('A Docker, Gradle és npm helyi beállításainak már létezniük kell.')
    config = json.loads(original[docker])
    if config.get('credsStore') or config.get('credHelpers', {}).get('ghcr.io'):
        raise ValueError('A Docker külső hitelesítést használ, a fájlok változatlanok.')
    entry = config.get('auths', {}).get('ghcr.io', {})
    if not entry.get('auth') or entry.get('identitytoken'):
        raise ValueError('A Docker ghcr.io bejelentkezése hiányzik vagy eltérő típusú.')
    username, _, current = base64.b64decode(entry['auth'], validate=True).decode().partition(':')
    properties, npmrc = original[gradle].decode(), original[npm].decode()
    if username != ACCOUNT or setting(properties, 'gpr.user').group(1).strip() != ACCOUNT:
        raise ValueError('A Docker vagy Gradle másik fiókot használ.')
    values = {'Docker': current, 'Gradle': setting(properties, 'gpr.key').group(1).strip(),
              'npm': setting(npmrc, NPM_KEY).group(1).strip(),
              'Projects': (original[projects] or b'').decode().strip()}
    if mode == 'check':
        if len(set(values.values())) != 1:
            raise ValueError('Eltérés a Dockerhez képest – ' +
                             ', '.join(k for k, v in values.items() if v != current))
        verify(current)
        return
    if mode == 'prompt':
        if not sys.stdin.isatty():
            raise ValueError('A rejtett beíráshoz terminál szükséges.')
        warnings.simplefilter('error', getpass.GetPassWarning)
        token = getpass.getpass('Új közös GitHub-token (üres Enter megszakítja) → ').strip()
        if not token:
            raise SystemExit('Megszakítva.')
    else:
        token = current
    verified = verify(token)
    if current != token:
        entry['auth'] = base64.b64encode(f'{ACCOUNT}:{token}'.encode()).decode()
    desired = {
        docker: original[docker] if current == token else (json.dumps(config, indent=2) + '\n').encode(),
        gradle: update_setting(properties, 'gpr.key', token).encode(),
        npm: update_setting(npmrc, NPM_KEY, token).encode(),
        projects: (token + '\n').encode(),
        status: (json.dumps(verified) + '\n').encode(),
    }
    apply_changes(original, desired)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    choices = parser.add_mutually_exclusive_group()
    choices.add_argument('--check', dest='mode', action='store_const', const='check',
                         help='Compare all four stores and validate access without writing')
    choices.add_argument('--from-docker', dest='mode', action='store_const', const='docker',
                         help='Synchronize the other three stores from the current ghcr.io login')
    args = parser.parse_args()
    projects = project_token_path()
    if args.mode != 'check':
        projects.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    directory = os.open(projects.parent, os.O_RDONLY | os.O_DIRECTORY)
    try:
        fcntl.flock(directory, fcntl.LOCK_EX | fcntl.LOCK_NB)
        synchronize(Path.home(), projects, args.mode or 'prompt')
    finally:
        os.close(directory)
    print('Docker, Gradle, npm és Projects egyezik. A GitHub-jogosultságok rendben vannak.')


if __name__ == '__main__':
    try:
        main()
    except urllib.error.HTTPError as error:
        sys.exit(f'A GitHub elutasította a kérést (HTTP {error.code}).')
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(str(error))
    except (KeyboardInterrupt, EOFError):
        sys.exit('Megszakítva.')
