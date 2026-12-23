# MyScoutee Roadmap

Project boards, delivery history and AI usage across the portfolio.

| Project board | History |
| --- | --- |
| [MyScoutee](https://github.com/users/fssrepository/projects/2) | [Snapshot](guides/statistics/myscoutee/README.md) |
| [MyScoutee Template](https://github.com/users/fssrepository/projects/6) | [Snapshot](guides/statistics/myscoutee-template/README.md) |
| [MyScoutee Old](https://github.com/users/fssrepository/projects/3) | [Snapshot](guides/statistics/myscoutee-old/README.md) |
| [E-Kozig](https://github.com/users/fssrepository/projects/4) | [Snapshot](guides/statistics/e-kozig/README.md) |
| [Millennium Math Problems](https://github.com/users/fssrepository/projects/5) | [Snapshot](guides/statistics/math/README.md) |
| [AI Pilot](https://github.com/users/fssrepository/projects/7) | [AIP-1 and measurement](guides/statistics/ai-pilot/README.md) |

## AI activity

The heatmap covers **4 February – 27 October 2026**. The [task ledger](guides/statistics/README.md) includes the December work separately.

| Measurement | Tokens |
| --- | ---: |
| Codex account — lifetime usage at the October checkpoint | **46.615 billion** (46,614,991,795) |
| Heatmap — combined recorded daily usage across three accounts | **48.862 billion** (48,861,563,996) |

Both figures include cached input. The account reading includes a September correction. The heatmap preserves the original September data. These figures overlap each other and the task ledger.

![Daily AI token usage](guides/statistics/media/token-activity.png?v=c9d4aa233dec)

[Measurements](guides/statistics/myscoutee/measurements.json) · [Method](guides/statistics/myscoutee/METHOD.md) · [Daily totals](guides/statistics/account-coverage.json)

[MyScoutee](guides/statistics/myscoutee/README.md) · **140 measured tasks** · **49,051,120,823 tokens** · **1,261.275 allocated h** · **$36,036.85 estimated Standard API equivalent**

## AI Pilot delivery

[AIP-1](https://github.com/fssrepository/myscoutee-roadmap/issues/169) connects the [AI Pilot repository](https://github.com/fssrepository/ai-pilot) to its [Project board](https://github.com/users/fssrepository/projects/7). It records the Qwen inspection playground, Adaptive Llama and Repair Graph experiments, and the contextual `guides/` documentation. The repository history is consolidated into the single [`[AIP-1]` commit](https://github.com/fssrepository/ai-pilot/commit/1734b8373561b1a8a4d9d480349e48047ce1edc6).

Measured through `2026-10-27T18:56:15.654Z`: **55,517,627 tokens**, **3.297411 active / 0.223150 incremental allocated hours**, **449 unique responses**, **$78.50 estimated Standard API equivalent**. Concurrent MSC-122 time keeps its prior allocation. The [AI Pilot snapshot](guides/statistics/ai-pilot/README.md) explains the boundary and evidence.

[Reconstruction tools](guides/history-tools/README.md) · [License: AGPL-3.0](LICENSE)

## Latest mathematical delivery

[MATH-19](https://github.com/fssrepository/myscoutee-roadmap/issues/167) is **Done**: Lean verifies the unrestricted PNT-2/7/8/12/14 counterexamples, Cauchy identities and finite Gram-Schur inequality. **75 theorems, 259 audited declarations**, four expected proof rejections and C++ comparisons pass.

Full task: **14,834,641 tokens**, **0.823521 active / 0.798249 allocated h**, **$21.07 estimated Standard API equivalent**, **gpt-6-astra / high**, through `2026-10-25T16:43:58.451Z`. The previous 18-minute figure covered only the continuation. [Complete task and Project snapshot](guides/statistics/math/README.md).

## MyScoutee 1.6

[MSC-142](https://github.com/fssrepository/myscoutee-roadmap/issues/182) combines workspace image access, the shared article covers, consent, Firebase startup and Android build 1 in [1.6.1](https://github.com/fssrepository/myscoutee-backend/releases/tag/v1.6.1).

[MSC-142](https://github.com/fssrepository/myscoutee-roadmap/issues/182) · **203,821,321 recorded tokens** · **4.395 allocated h** · **$113.65 estimated Standard API equivalent**

[1.6.0](https://github.com/fssrepository/myscoutee-backend/releases/tag/v1.6.0) shipped with Go and Angular. [Template](https://github.com/fssrepository/myscoutee-template/releases/tag/v1.6.0) supports seven server languages. [MSC-141](https://github.com/fssrepository/myscoutee-roadmap/issues/181) closed with **75,416,107 tokens** across 517 responses.

[MSC-133 to MSC-142](guides/statistics/myscoutee/README.md#december-releases) · **4,134,686,505 tokens** · **90.854 allocated h** · **$2,340.51 estimated Standard API equivalent**

## MyScoutee 1.5.2

[MSC-132](https://github.com/fssrepository/myscoutee-roadmap/issues/172) established the Java baseline and language selection for [MyScoutee](https://github.com/fssrepository/myscoutee-backend/releases/tag/v1.5.2) and [Template](https://github.com/fssrepository/myscoutee-template/releases/tag/v1.5.2). [Android build 7](https://github.com/fssrepository/myscoutee-mobile/releases/tag/v1.5.2) includes the matching frontend.

## MyScoutee 1.5.1

[MSC-131](https://github.com/fssrepository/myscoutee-roadmap/issues/171) covers connection readiness, Dating navigation and mobile delivery. Dating starts in Lite for new and existing members without a saved choice. The profile switch restores the full Advanced menu and shows its unread count in either mode. The same profile request supplies the preference and counters.

The [backend partial update](https://github.com/fssrepository/myscoutee-backend/releases/tag/v1.5.1) includes the migration for existing profiles. The [template](https://github.com/fssrepository/myscoutee-template/releases/tag/v1.5.1) keeps its own migration and navigation. The [Android APK](https://github.com/fssrepository/myscoutee-mobile/releases/tag/v1.5.1) bundles the updated interface and checks for newer builds through existing API responses. The full installer stays at 1.5.0.

## Latest laboratory delivery

[MSC-130](https://github.com/fssrepository/myscoutee-roadmap/issues/170) is **Done**: standalone Go 2FA and identity lab, Elastic Stack, Big Data, infrastructure and security labs, architecture guidance, and related source/document updates. Participating repositories have one consolidated `[MSC-130]` commit each; the 2FA repository has a single root commit. The 29-repository workspace audit found clean, synchronized current branches.

Measured across **14 retained Codex sessions** through `2026-10-28T04:07:42Z`: **506,533,141 tokens**, **8.113536 active / allocated hours**, **4,624 unique responses**, **$136.26 estimated Standard API equivalent**. Later Git/roadmap closeout is outside this cutoff. [2FA guide](https://github.com/fssrepository/myscoutee-2fa/blob/master/guides/publication/manuals/MyScoutee_2FA_Technical_Guide_EN.pdf) · [Measurement](guides/statistics/myscoutee/measure-msc130.py).

## Latest CI/CD delivery

[MSC-129](https://github.com/fssrepository/myscoutee-roadmap/issues/168) is **Done**: CI/CD lab, integrated release/dependency flow, accepted template monolith/KVM/VMware, three branded manuals, permanent Pages branches and centered document loading. The GitHub Actions conversion is included and inactive. Sources remain **1.5.0**; no Netcup deployment.

**337,935,588 tokens**, **15.062277 active / 15.062277 allocated hours**, **2,774 unique responses**, **$426.03 frozen Standard API equivalent**, through `2026-10-26T15:05:40Z`. Five retained sessions; shared effort counted once.

## Previous product delivery

[MSC-128](https://github.com/fssrepository/myscoutee-roadmap/issues/165) is **Done**: shared loading/session/localization fixes, main/template **1.5.0** releases, GitHub Pages and signed full installers are published. Netcup runs the final main DEB: **9 healthy containers, 13/13 public checks**. The template installer includes the corrected client tools. [Main release](https://github.com/fssrepository/myscoutee-backend/releases/tag/v1.5.0) · [Template release](https://github.com/fssrepository/myscoutee-template/releases/tag/v1.5.0).

Measured **24–25 October 2026**, through `2026-10-25T15:53:20.632Z`: **663,694,269 tokens**, **17.308352 active / 17.308352 allocated hours**, **3,764 unique responses**, **$222.41 Standard API equivalent**, across **ten Codex sessions**. Corrections and reverted work are included; repeated response IDs and parallel time count once.

At the MSC-128 checkpoint: 126 measured tasks; 43,227,640,078 tokens, 1,121.982 allocated h and $32,841.01 API equivalent. Costs are estimates, not invoices. These task measurements overlap account readings and are not added to them. [Measurement details](guides/statistics/myscoutee/README.md).

## Previous delivery

[MSC-126 — MyScoutee 1.4.5](https://github.com/fssrepository/myscoutee-backend/tree/v1.4.5): loading groups, semantic translations, preferred-language/backend cache startup and guarded WebP/catalog/demo-lifecycle migrations. Main and applicable template releases, five GHCR images, Components 1.4.5 and standalone artifacts are published. Netcup runs 1.4.5 with **13/13 public checks**, nine healthy containers and retained production users/original media. VMware is verified. Installed DEBs remain 1.4.1; no new full template-host qualification or matched Lighthouse score is claimed. [Task](https://github.com/fssrepository/myscoutee-roadmap/issues/164) · [Evidence and remaining priorities](https://github.com/fssrepository/myscoutee-backend/blob/v1.4.5/guides/plans/MSC-126_LIGHTHOUSE_GAINS.md).

## Earlier delivery

[MSC-125 — MyScoutee 1.4.4](https://github.com/fssrepository/myscoutee-backend/tree/v1.4.4): temporary, nginx-controlled landing diagnostics with a bounded memory buffer, 15-second checkpoints for the first minute and early-exit flushing. Local permission/popup/auth/render/error signals, including bounded cleaned errors and load/lifecycle/prerender/user-activation observations, go to a separate nginx log; ordinary API events are retained in the normal log. GitHub releases and GHCR nginx aliases are published and deployed to Netcup. **13/13 public checks passed** on the lifecycle-diagnostic update, all nine containers healthy; only nginx changed. Installed DEB remains 1.4.1 and API image 1.4.2. The overwritten 1.4.4 also fixes stale notification identities after logout, preserves authenticated/background server cleanup, and passes 106 notification/session regressions. The final diagnostic-detail revision passes 59 Node and 23 analyzer checks, plus a live lifecycle/error-detail round trip and original HTML request header hints. The observations do not establish the reason for an early departure. [Release notes and evidence](https://github.com/fssrepository/myscoutee-backend/blob/v1.4.4/guides/releases/v1.4.4.md).

MSC-125 measured period: **20 October 2026, 08:41:34.758–22:53:55.173 UTC**. **266,804,531 tokens**, **8.059066 active/allocated hours**, **1,526 responses**, **$85.13 Standard API equivalent**. Recovered from the dedicated implementation/release session; corrections and reverted work included.

## Versioned source release

Release `v1.5.0` provides a source archive and SHA-256 checksum through GitHub
Releases. The archive is built directly from the version tag. This repository
contains roadmap documents and reconstruction tooling, with no runtime image.

## Local GitHub access

Run `./github-access --check` to compare Docker, Gradle, npm and Projects and
check the account and scopes with GitHub. Run `./github-access` to rotate the
shared classic token at a hidden prompt. If the Docker login has already been
updated, `./github-access --from-docker` synchronizes the remaining stores.
Keep the token out of command arguments, chat and Git.

The command verifies the `fssrepository` account, the MyScoutee board and the
existing `project`, `write:packages` and `delete:packages` scopes before saving.
It updates only the inline `ghcr.io` login in `~/.docker/config.json`, the
`gpr.key` line in `~/.gradle/gradle.properties`, the GitHub Packages entry in
`~/.npmrc` and the private Projects credential under `.local/private/projects/`.
The Git credential store is independent. A failed write triggers rollback.
After a machine interruption, run the check again. Containers with a bind mount
of a single credential file may need recreation to pick up the replacement.
