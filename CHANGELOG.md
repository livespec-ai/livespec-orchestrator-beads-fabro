# Changelog

## [0.346.7](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.346.6...v0.346.7) (2026-12-04)


### Bug Fixes

* a new dispatch no longer re-exports every host span file line it already sent (bd-ib-xkwdap) ([f899be4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f899be4cbbfa5917068dda3ea6169cb4d54196df))
* the OTLP receiver stops exporting factory Codex spans that carry no token or usage count (bd-ib-xkwdap) ([2e7b903](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/2e7b903b4f6f81a51f260f3e1c8e7cf0540326f2))

## [0.346.6](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.346.5...v0.346.6) (2026-11-24)


### Bug Fixes

* a sibling tree sharing a declared source tree's name is not product (bd-ib-d3pdrv) ([ec9d100](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/ec9d100658fc73a3817d5594bdf878f6f71f0656))
* an offset-less Red or Green trailer instant contributes no gap sample instead of raising at the calibration boundary (bd-ib-d3pdrv) ([2ee0bb6](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/2ee0bb6af6b38e474bfb93f4c6011f55c42d5d2b))
* an offset-less timestamp is invalid provenance, not a comparison crash (bd-ib-d3pdrv) ([a38a9cc](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/a38a9cc64ac605ca2044c5bc72c302840e45d642))
* journal each completed cycle's measurements beside the calibration record (bd-ib-d3pdrv) ([5e025e8](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/5e025e8977d985e6464631af55110d8175d52667))

## [0.346.5](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.346.4...v0.346.5) (2026-11-23)


### Bug Fixes

* the Green gate preview grades gate 02 as the real Red amend and names failed lefthook steps (bd-ib-jujcv7) ([72a39eb](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/72a39ebd2268d4cfb54c55c16b2f699e0bfe6be6))

## [0.346.4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.346.3...v0.346.4) (2026-11-23)


### Bug Fixes

* **dispatcher:** recover the target repository's installed build commit from the install registry without LIVESPEC_INSTALLED_PLUGIN_ROOT (bd-ib-iwhugc) ([6542dcc](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/6542dcc7b6a803c299ab0f283463a027c1dbfe50))

## [0.346.3](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.346.2...v0.346.3) (2026-11-23)


### Bug Fixes

* reader command nodes read the forge from an INTERIM owner-only inputs file and carry no App input (bd-ib-zf2kdh) ([229cadd](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/229cadd53af398fd5c07c6935a425dc9dc27c092))

## [0.346.2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.346.1...v0.346.2) (2026-11-23)


### Bug Fixes

* the publication broker is shipped in the helper bundle, not read from the target clone (bd-ib-2cye52) ([97416e6](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/97416e6fe9dfdbd26117050d9c9281ae37c9bdf4))

## [0.346.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.346.0...v0.346.1) (2026-11-23)


### Bug Fixes

* **incident:** every link of a pre-swap chain is read by stable repository id, not only its genesis (livespec-dev-tooling-vpuvdy, plan livespec-dev-tooling-bqnzcm) ([0340cea](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/0340cea35f83f7ced6d74f8111b99ab427e5d7e0))

## [0.346.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.345.4...v0.346.0) (2026-11-23)


### Features

* an abandoned or drill incident chain retires through one sanctioned action (livespec-dev-tooling-zhonwq) ([5802777](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/580277788374c52e449ba48950007a7509c34b24))
* **incident:** the attempt authority record carries an optional workflow_paths list that only an attested receipt writes (bd-ib-apqwjc) ([01fa2c8](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/01fa2c8e36ab40d379f931668ae020e48a092b60))


### Bug Fixes

* a host Definition-of-Done judgement appends only its ending contract and subject to the unchanged dod_gate rubric (bd-ib-a4gjc5) ([b98651a](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/b98651a5820ae29009b7abb478c65361ee547407))
* a release-spec-tier press records the pressed heading as the tier record's generalization target (bd-ib-ib5ows) ([7c8f335](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/7c8f335f4e6a25bc39e5d91e6aa6a12f60596875))
* enter-repayment admits the first green master run descending from a landed commit whose own run was red only on another recorded incident's defect (bd-ib-ah5t7i) ([78b4197](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/78b41971f1f910596f38813cc0d767e9aef51740))
* **incident:** a pre-swap genesis is read by stable repository id, and an unreadable chain still refuses (livespec-dev-tooling-vpuvdy, bd-ib-r4xzme) ([f2f0d9c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f2f0d9c84c158f4616884a7f05ed819313661e09))
* key a Green-exempt completion to its commit rather than its message text ([f3f2b76](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f3f2b767d6469ffa05f85a35fc5b622d6dccc72e))
* limit the Green-exempt non-Python shape to the hook's implementation suffixes ([14af9f6](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/14af9f66b6109c2e9195f3984044365d55e2b414))
* **orchestrator-image:** no pipe into an early-exit reader under pipefail (bd-ib-k3xswd) ([4a94121](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/4a94121e3a2f89136877283af9caf49e0f86a599))

## [0.345.4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.345.3...v0.345.4) (2026-11-22)


### Bug Fixes

* a Green turn that changed the Red test file has it restored from the Red commit at the end of the green node (bd-ib-v2amjz) ([6b6a1b5](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/6b6a1b5146d034630944b5babc0dbb2007add6ec))
* **bd-ib-2cye52:** an agent stage mints a read-only installation token ([3e1b304](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/3e1b304d838fa59c55a1ccf44efca665687de565))
* label a dispatch whose goal carries preserved-work riders seeded, never fresh ([facc91c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/facc91c20a37a4d048d18586158af054e51c6193))

## [0.345.3](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.345.2...v0.345.3) (2026-11-22)


### Bug Fixes

* a seeded launch of a complete preserved tree reaches publication only through the run's own stages (bd-ib-orez2i) ([ca38608](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/ca38608af88abe2fddf15cfd1f9b703113d09fc1))
* **bd-ib-ssipvb:** the credential helper serves a real git fetch over http ([3616b43](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/3616b43d17170b4908b0da8bf3111391af380fe4))
* only a seeded run's untouched carried seed takes the carried-seed route to commit_green (bd-ib-orez2i) ([6fb94f0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/6fb94f05f653bcbd022fd394bd46dea27dd04fd6))
* the app-reach preflight journals an unreadable installation listing as unknown and pins the 3668528 incident (bd-ib-bt73a7) ([32cb42e](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/32cb42e3fd9ce60e550f1cac70ef64fda85bc864))
* the app-reach preflight refuses a target the serving App's installation does not cover, even when the target is readable (bd-ib-bt73a7) ([f707d06](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f707d068ead4051345d48063368b5dd6180d79a2))
* the publication guard takes the stage from the dispatcher record, not LIVESPEC_AGENT_STAGE (bd-ib-ssipvb) ([f8e19b1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f8e19b1f615b11a7bf450514a555993107e3762e))

## [0.345.2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.345.1...v0.345.2) (2026-11-22)


### Bug Fixes

* a resume refusal names the journal row it lacks for the run that has none ([33b4cb2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/33b4cb2a6351373fdd85b4ec120e445b6e45404d))
* let a repair turn repeat its commit wait until the verdict (bd-ib-fj3rjo) ([85cf6a4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/85cf6a478877566912933e4b6d2670cc6d65155e))
* only engine checkpoints classify a runner commit as overtaken (bd-ib-fj3rjo) ([430fced](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/430fced6179c1a91d2f6ecbbf123ad92f95ae33f))
* record an empty output tail when a failing preview hook wrote nothing ([710ba20](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/710ba2025095e7a79f157baf65951f3df73c767a))
* redact credential-shaped values from the gate preview's recorded output tail (bd-ib-p66ucz) ([bb178fc](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/bb178fcafe282f70e5768912ae48dede5475ad23))
* run the publication broker as its own executable process (bd-ib-yr2rlx) ([cec8489](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/cec8489ac675e16ecccaf882cee6a4a9dacfd55b))
* the fleet-launch gate samples scenario 23's signal stability loops fewer times by default, so a loaded CI runner stays inside the 900s scenario bound (bd-ib-ftfjda) ([79eff7b](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/79eff7b0277a444d3d527ac575d564953e35a08d))

## [0.345.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.345.0...v0.345.1) (2026-11-21)


### Bug Fixes

* a Red turn that ends with no preferred label on a seeded tree that already carries the change routes to green_admission or already_satisfied_route, never to commit_red (bd-ib-qmcode) ([4ed09d4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/4ed09d4f404bedd63224e1030e6733960e3734c9))
* needs-attention names the repository from a resolved root so a relative --project-root . keeps its hygiene candidate ids valid (bd-ib-sliucq) ([8c260b6](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/8c260b66d8bdcb123e5074f88c401a3175f72f54))
* report every short coverage file's figures ([880091c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/880091c92c36af4726349c018c7e1c6b3c6d83c5))
* retain coverage figures independently of total ([9e09563](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/9e095632b4eaf4f7719aab99ee12028742c82fe2))
* retain figures for every short coverage file ([a52ecac](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/a52ecacb2f9c63d2cbef43dfbeb2aef7de7735e0))
* run a publication stage's hooks and gates without the forge credential, reaching a push only through the credential helper (bd-ib-b3nosr) ([a90cd8e](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/a90cd8e7b0410d54c23cb035b4ed36087b61022f))
* **workflow:** state the run-owned-tip lease republish contract and drop dead repair_pending ([13e7299](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/13e729951d1fe87f9c41bb6f17c6e9a45e4d8bb1))

## [0.345.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.344.2...v0.345.0) (2026-11-21)


### Features

* central-factory-selection claude_credential_policy mode (overseer-nspnuw) ([d2b5ee0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d2b5ee0313d4487fe713a9447a4b86688e8d98ad))

## [0.344.2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.344.1...v0.344.2) (2026-11-20)


### Bug Fixes

* a gate preview that outlasts its caller's tool call prints progress naming the hook step and leaves a pollable running-then-verdict record (bd-ib-42erfz) ([dfa50f2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/dfa50f2b6c7e8eed50f8cdaea2109a8277a65e06))
* judge a seeded Green clean only against the dispatch base ref ([9efa50f](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/9efa50f0987dfc7e364feaf1ad441d599a779681))
* name the work item and dispatch base on the already-satisfied terminal ([d967014](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d96701402c51d7875fa8a29452d9ba47df297165))
* the gate preview's progress line leads with the running just command, since lefthook prints a step's header only when it finishes (bd-ib-42erfz) ([5b731fb](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/5b731fb9061898f9d743825e5ccd8cfcaff3e019))

## [0.344.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.344.0...v0.344.1) (2026-11-20)


### Bug Fixes

* a green gate preview runs the hook under the environment the hook's own just exports, including test_nprocs (bd-ib-awyije) ([d436c9f](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d436c9f7350d7feebdd2b3758af7fa0c7c8f2bae))
* resolve the credential wrapper and ledger mode from the --repo target ([65111c5](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/65111c535cd8216d9f4fea6de45591ec0a2f1f79))
* the gate preview's per-file-coverage step runs only the changed modules' tests, so a green turn's preview no longer costs a full-suite lap (bd-ib-pxecmp) ([291f06d](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/291f06d0b97f8603f6395c6058f63e9e2304e48d))

## [0.344.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.10...v0.344.0) (2026-11-19)


### Features

* admit merged proof-only resumes ([ee4dd8f](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/ee4dd8fee53486994db4a9aa80b28ef69fdd9f21))


### Bug Fixes

* record the parking record a merged proof-only resume runs under ([381a97a](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/381a97af4a3cbf66b0941c3e7669dec95d3a142f))

## [0.343.10](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.9...v0.343.10) (2026-11-19)


### Bug Fixes

* a final-patch run-files read with null contents is read from each entry's unified patch instead of refused, so a finished run's work is published (bd-ib-ph62fj) ([2395ab1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/2395ab1ef663e45c4bfb2d7714e4cd796eae2528))
* dod_gate check 5 has the finding name the released-build requirement for a prompt or workflow file the item changes (Refs bd-ib-w3l7rs) ([710217b](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/710217bb30468f8dca2c7989efb7982703600544))

## [0.343.9](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.8...v0.343.9) (2026-11-19)


### Bug Fixes

* a pull-request read gh rejects field-by-field drops an optional field and retries, and blocks naming a field it cannot do without (bd-ib-o657q3) ([104619d](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/104619d72276aea87dc8a322f7217611441827cf))
* an unreadable merge-queue answer reads as membership unknown, journaled, and a stranded handoff never reads unknown as the pull request leaving the queue (bd-ib-o657q3) ([f606b47](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f606b4774bc52557f6bcc8e61d9fda10f5313345))

## [0.343.8](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.7...v0.343.8) (2026-11-19)


### Bug Fixes

* the pull-request read asks gh only for fields it lists and reads queue membership through graphql (bd-ib-o657q3) ([2919105](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/2919105a3875f41166057a2682664b4286116bf2))

## [0.343.7](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.6...v0.343.7) (2026-11-19)


### Bug Fixes

* a commit-refusal brief names each LLOC soft-band file the failed target reported (bd-ib-splwtk) ([1f5418e](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/1f5418e24b8bc7383753e536c75b6d1e19826a6e))
* the sandbox gh wrapper runs its mint helper outside coverage's subprocess hook (bd-ib-ompbgu) ([08c0b06](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/08c0b063d7cf6b308cc00a1216d609ed466c51d2))

## [0.343.6](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.5...v0.343.6) (2026-11-19)


### Bug Fixes

* a failed commit run's repair brief carries each failed target's own output (bd-ib-2bombh) ([d512794](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d5127945712e58fefb81de9527a0be6437ff145e))
* red - an executed recapture route stops re-capturing against a stale declared publish head and names the stale-head cause (bd-ib-chonmf) ([860102e](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/860102e8ee52fb42ac4becc55114989163fbb10c))
* red — every script under fleet-launch/ carries the PROVISIONAL and EXPERIMENTAL banner, and a test fails the build for one that does not (bd-ib-mflywb) ([8100a3e](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/8100a3e303194e7a262963db91b847c158f88ab7))
* red — the pre-commit hook admits a shell-only Red commit that adds a failing fleet-launch scenario and still refuses one that breaks an existing scenario (bd-ib-6sfwgo) ([9d329bf](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/9d329bf7fe382142f94671045ee0156c44cb091f))
* the green handoff comparison reads every stated form of the preview result (bd-ib-lhwlxr) ([bf1db3d](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/bf1db3d8c4311f6811b4f898f040b868987e7f9a))
* the green handoff comparison reads wordier exit-status phrasings (bd-ib-lhwlxr) ([8305295](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/83052950de3071738daba678bf47c359f987bcff))

## [0.343.5](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.4...v0.343.5) (2026-11-19)


### Bug Fixes

* **fleet-launch:** restore-guard --fresh reads the plugin root from the resolver stdout only (bd-ib-2yibku) ([3304cca](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/3304ccab09e1d4ce22b3cfd9fedcadfe1ce28682))
* red — the pre-commit hook accepts a Red commit that adds a failing fleet-launch scenario and still gates every other scenario (bd-ib-ganm6d) ([6a97cdd](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/6a97cdd829c1d47a11788fa1580d1eddf24dd2a9))

## [0.343.4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.3...v0.343.4) (2026-11-19)


### Bug Fixes

* **fleet-launch:** a seat ticket passed --fresh records the fresh ruling, or refuses and launches nothing (bd-ib-2yibku) ([3e13ff6](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/3e13ff693b46928f231520dcfdcfb1cfb9eee0bc))

## [0.343.3](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.2...v0.343.3) (2026-11-19)


### Bug Fixes

* red — a seeded run's staged repairs land as the run's commit instead of ending commit_green with SEEDED_RED_PASSES (bd-ib-hxifbi) ([84288a4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/84288a41b8da038642192e5cc390a747300392d1))

## [0.343.2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.1...v0.343.2) (2026-11-19)


### Bug Fixes

* red — a seed ruling naming a stale seed is reseeded onto the default branch tip (bd-ib-nlofrn) ([b459107](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/b45910760894cc860a4ec9c664b625b20afc9b88))

## [0.343.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.343.0...v0.343.1) (2026-11-18)


### Bug Fixes

* red — a seeded Red the engine checkpoint chain never carried is rebuilt from the seed for commit_green (bd-ib-5ypy5v) ([2609e6d](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/2609e6da2918ce501de2ad645ec8d474d1040e31))

## [0.343.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.342.0...v0.343.0) (2026-11-18)


### Features

* red — workflows resolve the gh-refresh bundle from the one default root (bd-ib-2x6orj) ([743aee8](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/743aee86b7fa801e70e476791ae69054ce745b53))

## [0.342.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.341.1...v0.342.0) (2026-11-18)


### Features

* red ([aa63653](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/aa636531e7b4cb81feee3235f219c5ba348d7088))
* red — per-host shared cache of the full-ledger bd list dump (bd-ib-ayxi2l) ([f8a0ef7](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f8a0ef7ee19796de9e16141a3e5a1548e647c434))

## [0.341.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.341.0...v0.341.1) (2026-11-18)


### Bug Fixes

* a split-graph commit_green amend takes the affected-tests gate by naming the implement turn to the commit hook (bd-ib-cthvom) ([06cd7c0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/06cd7c0d5150fe576aac6d1048324e533413d60a))
* refresh a handed-off BEHIND pull request through a resumed run (bd-ib-us5l3f) ([85da48b](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/85da48bb79eeaa097585792da3dfe6794b3e995e))

## [0.341.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.340.0...v0.341.0) (2026-11-18)


### Features

* red ([debca37](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/debca37acff14611eb9c8091f0158b8bd1fda82c))
* red ([7b4222a](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/7b4222a598e8ab5006143de41c0390b06be4fc7f))
* red ([081857b](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/081857b644eddf8809c6be67d166c2a69049e75c))
* red ([ea744d3](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/ea744d350bc9fa4618eb7c091a6356d712db80a0))
* red ([5f0b618](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/5f0b6188bcee3f57ddb13dbb7ccb1f8f75fb9874))
* red ([14870f1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/14870f13c1729d0281933fdd71eb257ba9f3c47b))
* red ([e15d48d](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/e15d48d5b3fda84961173253c6c3d3c3afc34368))


### Bug Fixes

* **dispatcher:** a breakage item files with manual admission until the per-job dedupe ships (bd-ib-voazyv) ([5b21613](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/5b2161340be4e875050b6866805967e8bfaeec52))
* **dispatcher:** the gh-refresh bundle materializes outside the run's working tree (bd-ib-kzgpzm) ([323d149](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/323d1497b369ae94d446a7bed65a357d6fcb3437))
* **fleet-launch:** an unset orchestrator repository is the checkout that holds config.sh, not the first registry projectPath (bd-ib-ctunsl) ([4966010](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/4966010f385dc47acf3a4ecc69ed68c5d1f0fc82))
* **fleet-launch:** resolve installed builds through canonical paths ([59e38e3](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/59e38e34a1425010aae18c86c4e5ecae067380fa))
* **fleet-launch:** screen the spec-change tier hold before a launcher takes a ticket (bd-ib-kix22a) ([3fc2ddd](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/3fc2ddd0d04a071546eac0d5495a413bcb42a652))
* settle node unstages a failed commit run's work before its checkpoint ([e45eb1d](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/e45eb1d4c34168dbbc2c979702e8e6de88cf7b8e))

## [0.340.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.339.0...v0.340.0) (2026-11-18)


### Features

* red ([1f766db](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/1f766dbae4f115c618ec3ce69796798d6f08400e))
* red ([f344dda](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f344dda87a1f965760b86105b2871739d4ec3d06))
* red ([ed12d01](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/ed12d01be99fb00853c524c9c8c83dbc5c6280f6))
* red ([676fa7d](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/676fa7d9c09cb1db6d6ebc1ba462bf74274f2b42))


### Bug Fixes

* **fleet-launch:** the credential probe keeps the wrapper's refusal text instead of discarding stderr ([75f8e4c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/75f8e4cee112dba9ce61632c41bd6f51be3d51fb))
* **fleet-launch:** the probe-stderr harness case reads its log with case, not a pipeline reader ([d7f4287](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d7f4287194e42b12372265efc081384fc000e83c))
* persist the breakage key in the item capture creates so a failed annotation cannot cause a duplicate ([79ed0aa](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/79ed0aabcb24d2d4faf7c8fa3795c5220421380b))
* stamp the breakage key even when capture fails after creating the item ([0fd2b87](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/0fd2b87f1915cbc2babcc2ae93b27ad3a30c929e))
* take the breakage filing as one record instead of suppressing the argument-count guard ([f06a17e](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f06a17ecee616c82a61859887e538ad62e59bd1a))

## [0.339.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.338.1...v0.339.0) (2026-11-18)


### Features

* select the tests that import a changed module for the affected-tests gate (bd-ib-fde4ie) ([872aa04](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/872aa043fa1c776b966b819041dca7a50b655295))


### Bug Fixes

* **refresh:** a generated record the default branch carries out of order passes pr_refresh (bd-ib-myvlqz) ([20e3a3f](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/20e3a3f78723d482f4f6eeb6b131ce98daacbbfd))

## [0.338.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.338.0...v0.338.1) (2026-11-17)


### Bug Fixes

* a Red turn ending with a label no Red edge routes is refused without spending the admission budget (bd-ib-td5prc) ([d26b9d4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d26b9d41f7823122f51f74173e5570d22ee2f0bc))

## [0.338.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.337.0...v0.338.0) (2026-11-17)


### Features

* red ([e8203e2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/e8203e2a3227e4440371c0f3414fd68398dd0198))
* red ([3c8894b](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/3c8894b88bf582f6ddf4ebf4314024252867159c))
* red ([d9ac359](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d9ac3597326274d63912790e18c25a8555b03843))
* red ([6fdb635](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/6fdb635e317b047cb35f475c37875af310541473))
* red ([4123273](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/4123273f26d886aac2ef1e45df7542904d81b33b))


### Bug Fixes

* breakage pass paginates the failed run's jobs ([4c7e5cb](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/4c7e5cb7a040cddd676f8c770d9b09e40cd2cf53))
* **fleet-launch:** default queue-ranking sources, one atomic claim per item, TICKET_NS restarts only an existing ticket (bd-ib-k5zk2h) ([054f4d8](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/054f4d8705e5ed6207547f8103cf2cb236bd9627))
* keep moved session-headroom resolver docstrings ([0654b21](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/0654b21597113db09d9304cc96cb4a1e3948f052))
* remove session-headroom gate arity suppression ([03e0f4a](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/03e0f4a4dbba9f99449ad27bcab7ac48355558ef))
* the ended-run export is skipped under disk pressure and the run is still removed (bd-ib-cvilnl) ([f4e4850](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f4e48500493dcecdd96e5b3539962694ea791677))

## [0.337.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.336.2...v0.337.0) (2026-11-17)


### Features

* preserve the tree of any failed ending no needs-human ref carries (bd-ib-nckst7.1) ([80ceadf](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/80ceadf76967f6b7044fc47dc99085be1fb03250))


### Bug Fixes

* **fleet-launch:** case 23's signal probes cannot lose to the 5 s no-slot give-up or hang on a swallowed signal (bd-ib-5hgrtg) ([add4520](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/add452092bfcd24c6b8cc5f715efa4a70a9fe3f6))
* **fleet-launch:** every harness wait that only OBSERVES a launcher state gets a return-on-appearance bound of 30 s, not 5-15 s (bd-ib-5hgrtg) ([db3b5a4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/db3b5a4cae4b41dd08e4c1462f9e8ba40d8fcd83))
* **fleet-launch:** scenarios wait 30 s, not 5 s, for a launcher's repository-hold line (bd-ib-5hgrtg) ([aed417f](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/aed417f4e568aeb86292d22070fcb768f0ff0655))

## [0.336.2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.336.1...v0.336.2) (2026-11-17)


### Bug Fixes

* codex_yolo_gate reads a malformed owner override as absent, not as not fleet-listed (bd-ib-jojibd) ([b810f25](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/b810f25a3baa6d68948b652b44b6d7b397e6c52b))
* **incident:** drill-close writes the lifecycle status closed and waits out its claim transition on a re-run ([c97bdd7](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/c97bdd7854895c158c1a84a940518e68bf8ffb09))
* test_wrong_reset preserves a committed Green lap on a needs-human lap ref (bd-ib-nckst7.2) ([bd3a09c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/bd3a09c5e80f43924ccabfd38c50ec5b5b0c6972))

## [0.336.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.336.0...v0.336.1) (2026-11-17)


### Bug Fixes

* commit_red stamps the factory run id so commit_green finds its Red (bd-ib-eyhjwr) ([d78d0d3](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/d78d0d3ab40f6f81dfc023f1b5640a51ce9c8ba4))
* the availability probe carries the factory's github_app selection (bd-ib-55wrbx) ([1eca8c4](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/1eca8c4cb54085f312ed54abe92a9b2788e68ca1))

## [0.336.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.335.0...v0.336.0) (2026-11-17)


### Features

* **tier:** spec-change tier only for contract-bearing items ([5a3fec5](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/5a3fec5feefefe0c86786f5f1973d393e59561a6))


### Bug Fixes

* the journal tail cache re-reads a file replaced at the same path (bd-ib-gdt3qz) ([070b169](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/070b1696398c6970eaca4d8818d69fdecf527a8e))
* **workflow:** a commit_green Red-not-found refusal names the commits inspected and the run ids matched (bd-ib-eyhjwr) ([66688dd](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/66688ddbda216916d648c4370edc4f8319b74cc1))

## [0.335.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.334.1...v0.335.0) (2026-11-17)


### Features

* red ([7b7000f](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/7b7000f880599ea303f89b483b07d7505adbbb62))
* red ([03627bd](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/03627bd697552798d601f09baab447a2e1177dd0))


### Bug Fixes

* keep a stopped rebase resumable after a subjectless refusal (red) ([b3023ef](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/b3023ef0fc4bc1a7ce727c9fe66f9abf96e45581))
* **pytest:** the tmp hygiene fixtures survive tests that patch rmtree or stat and threads still writing at teardown (livespec-dev-tooling-jxhi63) ([eaadc46](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/eaadc46be8540c0f56df19aaffb26d6ac61cbb83))
* **workflow:** the publish fold keeps the authored message and runs no commit hook (bd-ib-jo3bl4) ([f15acbf](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f15acbf4a2456a26eda88a045a34fa30c7015681))

## [0.334.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.334.0...v0.334.1) (2026-11-16)


### Bug Fixes

* **pytest:** a passing test's tmp_path_factory.mktemp directories are removed so they cannot exhaust a host's /tmp inodes (livespec-dev-tooling-jxhi63) ([eaae685](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/eaae6850b09b944612cb82330e045d9d30f13315))

## [0.334.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.333.2...v0.334.0) (2026-11-16)


### Features

* **dispatcher:** numbered-slot Claude credential policy (overseer-iyfjbo R01) ([e972339](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/e972339c4b0b9290be5c03381e3ee963b468f8ab))


### Bug Fixes

* a red already-satisfied declaration on a seeded tree re-enters Red instead of ending unprovable (bd-ib-zji6m3) ([e9f3c3c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/e9f3c3cc46d07ca475ae8f78594239a32cdc0058))
* **dispatcher:** refuse a Claude credential operation without a usable declared policy (bd-ib-tvcbmc) ([294599c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/294599c7c4b644559c3bfc608d18b896dc809b6f))
* **dispatcher:** refuse admission before claim under the Claude credential policy (bd-ib-tvcbmc) ([cb50817](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/cb508175cc25a0156beed6169f61d958cf194411))
* **pytest:** a passing test's non-writable tmp_path tree is removed so it cannot leak inodes under the failed retention policy (livespec-dev-tooling-jxhi63) ([76bc357](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/76bc3575cb3b1f5904c7234b76accfb76c124362))
* **pytest:** a passing test's tmp_path files are removed so a suite run cannot exhaust a host's /tmp inodes (livespec-dev-tooling-jxhi63) ([4e8d874](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/4e8d874efd3dea582077991d73884fb0c48b26fd))

## [0.333.2](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.333.1...v0.333.2) (2026-11-16)


### Bug Fixes

* **coverage:** the suite coverage omits the test modules and measures first-party source (bd-ib-hjo7lb) ([f248d0c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/f248d0c56858034e139a927aa9dd8a938260a02e))

## [0.333.1](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.333.0...v0.333.1) (2026-11-15)


### Bug Fixes

* recognize the livespec-ai org factory App in factory provenance ([fcb169f](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/fcb169f15cd51c4c7e68660f91d3a5d9273fb1f6))
* red and green route their labels under the engine's output contract, and refuse labels the graph does not route (bd-ib-crvt34) ([1e6b349](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/1e6b349283ba8b058bcfa7bb615a1c59898f3f5b))

## [0.333.0](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/compare/v0.332.3...v0.333.0) (2026-11-15)


### Features

* a purely mechanical commit_green refusal re-enters green on its own budget (bd-ib-pyeiky) ([cede252](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/cede252172d07e7905b8e0403acb9359fe2d120c))
* **config:** route petri runs and host mints through the livespec-ai org App ([c9130f5](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/c9130f559a88733a7f3b4c2e332fbd4922ce8b5b))


### Bug Fixes

* a refusal is mechanical only when the check aggregate is the one failed hook command (bd-ib-pyeiky) ([87c4b3b](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/87c4b3b583bc709ad1251a95297af0bd5b57c01b))
* codex_yolo_gate fleet-lists an adopter under its resolved owner (bd-ib-2sdcgk) ([e808d57](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/e808d5706bcfcdfd0d5ca4db5fdf61c8e380d4a0))
* drive arms without --delete-branch on merge-queue repositories (bd-ib-hnj3td) ([8ec8481](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/8ec84818d108f9a10c8470318e23f6d47ce3f164))
* **fleet-launch:** exec the drive's wrapper chain so a stopped drive is reaped by the launcher (bd-ib-yax6gv) ([9707337](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/9707337438e302ccc73d8d38bde64b357b68190f))
* **fleet-launch:** reconcile the committed launchers with the running copies (bd-ib-yax6gv) ([efa6305](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/efa630523c633bef3fcf004a5f3a5137d523160f))
* **fleet-launch:** run a declared credential_wrapper argv whole, never dropped on its basename (bd-ib-yax6gv fix 3) ([b95b53b](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/b95b53bd1eaad349ba904994e17cceeb455cd2f4))
* **fleet-launch:** strip credential slots inside the target's committed wrapper chain (bd-ib-yax6gv) ([b64fbb7](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/b64fbb7b492edc27da8f55b545683bb96233238a))
* **reconcile-runs:** match the family wrapper by resolved path, not basename (bd-ib-ft426g) ([9d27a8c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/9d27a8c3be20a9f1d1722db2199823068474ad12))
* **reconcile-runs:** refuse an unreadable credential_wrapper instead of falling back (bd-ib-ft426g) ([c80b809](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/c80b8094bf64ad8652c91422aa71b61ba34befc1))
* **reconcile-runs:** run the pass under the tenant's committed credential_wrapper (bd-ib-ft426g) ([2fa740c](https://github.com/livespec-ai/livespec-orchestrator-beads-fabro/commit/2fa740cdc744929518ded7fe2b3e3e98e9059c90))

## [0.332.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.332.2...v0.332.3) (2026-11-15)


### Bug Fixes

* **fleet-launch:** cap case 10b load workers ([96b4319](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/96b43196d7cac6aee43adf3c91fb26640e94183f))
* the DoD judgement subject omits the incident chain's livespec-incident-* records (bd-ib-ikmfr4) ([483408a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/483408aa9b52f54b75dd3587a362c74495dd5982))

## [0.332.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.332.1...v0.332.2) (2026-11-15)


### Bug Fixes

* **docs:** cite the archived codex-yolo-sandbox plan where the hook, its test and the dogfooding guide point (bd-ib-r4xzme) ([bdce8bd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bdce8bd1f26ff93989b7936ae1f5cb3e69aa9633))

## [0.332.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.332.0...v0.332.1) (2026-11-15)


### Bug Fixes

* classify authored commits below engine checkpoints ([a92ffd1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a92ffd165d32fde88bff2b6f8db5d3000026139c))
* run Red commit from shipped plugin program ([a4fe071](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a4fe071e2e6fd7ba45b2ebdc65fd6cda3eb11ff1))
* ship every implement command helper ([405dd70](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/405dd70d4ad7612f9ec312a2e6d4e55fc8fad201))

## [0.332.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.331.0...v0.332.0) (2026-11-14)


### Features

* an impl dispatch launches its loop in the host's dispatch memory slice ([b63692c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b63692cecde477b7c7cc6cb7d405a5050e614648))
* carry an overtaken arming's measured conflicted paths to its terminal disposition ([a6b0fc1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a6b0fc1ea3b26493fa9855b45ec2caebe17b79b0))
* **dispatcher:** diff-apply reseed of a stale preserved seed onto the default-branch tip ([9491fbb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9491fbbe718c422814365977ed61017842afb39e))
* **incident:** recover-repayment-phases records the repayment phases a dispatch skipped (bd-ib-wz6bsa) ([12eb86a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/12eb86a5d91d0fa9236e8dd2c44779fe5c4db518))


### Bug Fixes

* a failed scoped launch of an impl dispatch falls back to one unscoped launch ([a4bf429](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a4bf4296a1bfe7b943adbe097a825a16a450147a))
* **incident:** recover-repayment-phases refuses an item outside the dispatch path as ineligible, not premature (bd-ib-wz6bsa) ([82b4bcb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/82b4bcb84e8af349368f576f2a72770efdacfb06))
* restore the is_dispatch_candidate design-record docstring verbatim after its move ([1bd24fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1bd24fa4d5f0c5e086a32cd94d06b35dd2bc9cb8))
* share reconcile journal snapshots ([f05013d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f05013d5274cc1b0028bbf1e597790b4f111ebfd))

## [0.331.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.330.0...v0.331.0) (2026-11-14)


### Features

* record repository preflight verdict ([92c1c2b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/92c1c2b1e376c717a909a839f0cdf938df5c1059))


### Bug Fixes

* key the held reader on the released spec identity ([2130790](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21307901c2c2ac354b2561871ded748b6ab2c8b0))
* match the recorded spec identity in the held reader ([3d003d9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d003d905141ce9800020317d58802f48887653f))
* require matching Definition-of-Done spec identity ([0079189](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/007918940844c4728348516ca2008089e9555874))
* share released spec identity ([9a08c71](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a08c71264605463aeeb0a3948380ca641048b2d))
* the repository preflight imports only what the registered build ships (bd-ib-v7aftf) ([40b5a7d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/40b5a7d917ddb03afcb8f02506bf961a047d73ed))

## [0.330.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.329.1...v0.330.0) (2026-11-14)


### Features

* list needs-human refs once per routing pass and on every resume route ([e458beb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e458beb8cddffc6f716e10508175e7d9b15a0f71))
* record repository preflight verdict ([f6061d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f6061d6053974cf46b8159e8907b34705be17640))


### Bug Fixes

* **dev-tooling:** fail the check suite on a shipped workflow graph with an unreachable node ([ded66bb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ded66bb6e5d23202b2e782ab598582aaf348ba98))
* key the held reader on the released spec identity ([9857433](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98574338c1e3e61cd0de76e299245529cbcca3f6))
* match the recorded spec identity in the held reader ([6b445d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6b445d5ccf36d94f97768ca237c32a5dc9f9a2ba))
* name move-to-ready as the remedy of a succeeded run's unmerged claim ([fc2c91d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fc2c91d8a1855c2f938687538c7008478921e62b))
* require matching Definition-of-Done spec identity ([1623675](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1623675edefcb85a8dcdb646fe7b8695d6237d4d))
* share released spec identity ([db3026d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db3026d2c589075b7d607b09b886f0ce1c60aaed))

## [0.329.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.329.0...v0.329.1) (2026-11-14)


### Bug Fixes

* **fleet-launch:** bound case 20c's deciding waits by the harness hang guard (bd-ib-2it27f) ([ab8775e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab8775ed6da49643f62a4e6e1bd7ddcda034e96e))
* **fleet-launch:** make hold-after-admission test deterministic ([f0902c3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f0902c3d6fbf8ab7cd8af1cf6296c2306fb0146e))
* **fleet-launch:** order stopped admission test ([664b4a7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/664b4a763631b3f625da11c18dfd540dfc54d4bf))
* **fleet-launch:** synchronize stub drive listing ([fca906c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fca906c868673730f4de6e92fd588aa658511130))
* resolve pytest path-spelled coverage nodes ([6d1bce6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6d1bce64e87a4ea1f15bcea958e7a5eece3683eb))

## [0.329.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.328.0...v0.329.0) (2026-11-14)


### Features

* split the implement graph into red and green command stages ([3e4d1a2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3e4d1a2be8d00ad8ad07445e54f5074a7da17507))


### Bug Fixes

* align Codex marketplace source registration ([573ffb0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/573ffb0b1a0987487339d6dde73b009897fd00cd))
* read the already-satisfied ending off a failed-folded run's final step ([252f985](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/252f985a69dea4d6514d6bb50b76b13f70f8dea7))
* sanitize engine history before publication ([8ed27e2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ed27e20e8538ac3297e6717186b99ca970a5384))

## [0.328.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.327.0...v0.328.0) (2026-11-13)


### Features

* **incident:** close a recorded scratch drill ([29316dc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/29316dc8b9897619157470083bf0174e97b073e9))
* red ([e41e7f0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e41e7f00d38fa63a737dc5fa6c101ba24df79675))
* repair refused publish draft pushes ([18e334c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/18e334c34dca99c28b7798cc9f551b569741f9ae))


### Bug Fixes

* **publish_draft:** restore the newline in the pre-push failed-target parser's printf ([7ad0adb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7ad0adbdd4ef092a52cc568641df4f5e488ad61f))


### Refactoring

* **incident:** keep the drill evidence helper docstrings verbatim ([ed19b84](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ed19b84631262f06ecaf8f02935faae0cdb7e0d6))

## [0.327.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.326.1...v0.327.0) (2026-11-13)


### Features

* materialize factory Driver hooks ([6e912d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6e912d6cc4b6a28d8831e69bbe95f1e380dd6e96))


### Bug Fixes

* bypass all-ref source scan for default branch ([1795989](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/179598978bb066eaaff4df5a699448dc1d826ab4))
* bypass all-ref source scan for default branch ([fe1fc07](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fe1fc0750ca80d758ed22b1332f430d4dcace356))
* needs_human fails closed when the engine run branch is not selected ([72ca46f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/72ca46f9ec3a7e78000770b40883026829d5092f))
* select the baked codex-acp adapter in the Codex Driver prepare step ([e42a5bc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e42a5bc412a5fa7b6a2ce6350571d7551fe033c9))

## [0.326.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.326.0...v0.326.1) (2026-11-13)


### Bug Fixes

* **fleet-launch:** make resume hold test deterministic ([b36f5a4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b36f5a4d7f4c8e0b3580e96f8258bc2ff4918eea))
* grade the accept valve per assertion through the host-leg decision table ([df27658](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/df27658706d59e01c31a2f48ba5cdd82f3c41565))
* re-land fix_commit_settle's exhausted cutoff with a routing directive on every exit 0 ([8eaf554](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8eaf554140b88eda763fad07e6eecd2d0bf42274))
* retain host verification per assertion ([6bd4555](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6bd455515a070f3fbf42b3a6c8e506893024df2a))

## [0.326.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.325.0...v0.326.0) (2026-11-13)


### Features

* read recovery liveness through factory credentials ([d8df6c1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d8df6c1594ad88b62efdd5d066eed2d4bc44e5c6))

## [0.325.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.324.0...v0.325.0) (2026-11-13)


### Features

* require every input-bound candidate ([0433c9b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0433c9b55020483eb11f74b22218e3f0742111ba))
* scope fix-turn commits to affected tests ([936752f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/936752f43aa0dd56a2e0ec0c98db83e77c8fe047))
* surface input-bound Definition-of-Done hygiene ([09ea8b9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09ea8b9fe469400363f180b8c379e0d32ba653aa))


### Bug Fixes

* compare input-bound candidates by occurrence count ([ce8d9a6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ce8d9a6931bd69c73519168e46334ca9ccf8bf53))
* **dispatcher:** attribute needs-human to its terminal route ([592f2ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/592f2ac6c38a9aec66dc87e58dee66208dfe9ca9))


### Reverts

* drop fix_commit_settle's routing schema from 171ca17b2 (bd-ib-woiqjm) ([ab4dbe8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab4dbe8126bbb22a5f7f258012005288d2d5eb29))

## [0.324.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.323.1...v0.324.0) (2026-11-12)


### Features

* materialize the implement gate preview ([b8f6749](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b8f6749c425a4d38560afa9d85f62330de6ea88e))
* preview implement commit gates ([3d5c628](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d5c62830edf55fbcc511f407a52a939d93763c0))
* preview the exact red test path ([be75ee3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/be75ee366f5d8d8a816c817283d01d4249c2fcfe))


### Bug Fixes

* avoid scanning unrelated processes in CPU checkpoints (bd-ib-5d5aue) ([47069f1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/47069f10ad8942ef97107a269474fcdb22d37dc6))
* count CPU of children started from drive worker threads (bd-ib-5d5aue) ([c1bb7db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c1bb7dbc93757059a25e070316f8d014b990a2b8))

## [0.323.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.323.0...v0.323.1) (2026-11-12)


### Bug Fixes

* every factory sandbox git process authenticates a github.com fetch GitHub refuses anonymously (bd-ib-awv2iu) ([7e7feb0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7e7feb0e9b71e5743343a9610c24d3cd0f8a3636))

## [0.323.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.322.0...v0.323.0) (2026-11-12)


### Features

* accept pytest node ids in Red handoffs ([da6374d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da6374dbbd090c8fbe4c0d9072f4bb09e8b74d33))
* amend shell-test Red commits by factory provenance ([78eecbc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/78eecbc75a2c565364b44d385d81ff55e541f26d))
* order recovery rulings by instant ([a7f1a7f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a7f1a7fe00664f7951a7ac3d57ecaee39c65a8e7))
* read imported plan code ([0474db7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0474db75311e9b6d6c7059c23671ee3ee1a87641))
* refuse Green without current Red provenance ([912f769](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/912f76903989a12f7f4a4b338f39ebda0736be8e))
* render imported plan code ([6e542e6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6e542e6a3bc9e741ddc5b20ed079e4886cd1e1cd))
* verify imported component trees ([c66e1a8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c66e1a8203def87b488959fca800ac82a7d3e82a))


### Bug Fixes

* commit_green folds only the current run's checkpoints ([98869d3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98869d3a73b7451025c6448b0db3e9273bd01472))
* judge imported components even when a record names an unowned release tag ([e7fa627](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7fa62733a4a6abb625f45eaf653bfc555d1e26e))
* reuse exempt spec-change tier records ([ca9a5ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca9a5ed0d3286226581b9b68fa78d95e1381da38))

## [0.322.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.321.0...v0.322.0) (2026-11-12)


### Features

* capture settled run work on immutable refs ([a0fcfdc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a0fcfdce4f77060217c3a82c9cbe1848df72c231))
* hold recapture-exhausted recovery routes ([47579f7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/47579f7ca8c1452588584983df292ae0b9169b4c))
* journal host judge final usage ([e05f364](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e05f3642e7e20a3e8a23773734c7e9bfc97631aa))
* mark host judge journals as awaiting final usage ([0d7e30f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0d7e30fc3723d4a492f15fa141d6e3c429cf9df8))
* materialize the WIP capture helper ([0b3016b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0b3016b4e6cf71252b85cc2b857436d3f749321f))
* name terminal preservation in recapture holds ([40b328b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/40b328b9e75fdad03114e658a8c084c8fc7abf52))
* prevent blind stream watchdog stall confirmation (bd-ib-7e4d7t) ([9a97dcc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a97dcc1ec550422dd0e2c6d5fd37a4dde4a38d3))
* release recapture-exhausted recovery routing ([171d121](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/171d121ce7cb9e2ea2411f2465214fde492247e5))


### Bug Fixes

* compare the WIP work-free guard to the default branch head on origin ([2a16993](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2a16993dde02b87c56a040e2ae1710d5d6d25d65))
* hold the production recapture-exhausted terminal stage ([1ce3b9d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ce3b9dd2b5f30389c32ca6c1a72ed05fe41f5a7))
* isolate WIP preservation from repository push URLs ([78bf804](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/78bf8048e7c4080b80ac6808ce06418ac3aeb5d3))

## [0.321.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.320.1...v0.321.0) (2026-11-12)


### Features

* compose every dispatch helper from one registry and fetch it in the sandbox (bd-ib-jrawlp) ([db91219](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db91219879e0560d7d64ba3d6db41ffb3614c276))
* fetch the run-from clones program as a helper and render only its plan (bd-ib-jrawlp) ([64dc23f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/64dc23ffcb6a0fea311daabdf7fe8a53f804497a))
* refuse a dispatch whose helper build commit the forge does not serve (bd-ib-jrawlp) ([9f13bd1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9f13bd1a5fa01f63476f47bd7a2a8060c92424c8))
* render the helper fetch and no helper source in every dispatch overlay (bd-ib-jrawlp) ([a992eed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a992eede3d68a05a694104fc481f6d0de8a496d6))


### Bug Fixes

* attribute release-spec-tier attestations ([66bd562](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/66bd562c33c290e9b22ac95bcd106f54a596c3a5))
* bound the sandbox helper fetch so a stuck forge fetch fails at 120 s naming the timeout (bd-ib-jrawlp) ([5bcbda8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5bcbda84c7f7da7b21f56b223476be00b8f7cb94))

## [0.320.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.320.0...v0.320.1) (2026-11-12)


### Bug Fixes

* **workflow:** restore the groom graph's Petri-valid review bound ([622eca9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/622eca9d8fb9773bb432adcdea71c30beb72ebe2))

## [0.320.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.319.0...v0.320.0) (2026-11-11)


### Features

* identify preserved descendants of published heads ([aae9eb7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aae9eb7a806d1cef456a961418b39529d5c4505c))
* judge non-feature item behaviour ([7860c6a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7860c6a9fb747457e1a16a0f25a09580a7d2b41e))
* **plan:** judge release rules per component ([c95dac3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c95dac3d4322ba671e090992bdc88db96f1874f1))
* refuse resumes that would discard preserved work ([4ca4d0a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4ca4d0a2b721a68e694838adca0a4076f937e10a))


### Bug Fixes

* compare a checkpoint seed's preserved tip with the published head ([40770d8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/40770d8d01a5f9b8a367b55eb897034135fe78f5))
* **dispatcher:** retain the run watch after a client drop ([fdcbefb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fdcbefbb96e7e8453b9c78272ff6b2fd57e588af))
* honor fresh recovery rulings ([c5fcc5a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c5fcc5a2c2fdb935427ed01d5cf4de891dc4e828))
* judge non-feature groom slices ([c8439a7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c8439a7e961f96f855c35557618d85a05c33e7f0))
* observe every groom judgement spawn ([8669d58](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8669d587d974891bb819b8a0832dbe2e7265f06a))
* record fresh recovery ruling routes ([01b7446](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/01b74461d40c0bbd5fd752f27fba5c214d71edc8))
* reject non-repository-relative release component paths ([bbd3392](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bbd3392ea8fd38ae9d1913729ca95599ab5f6be2))
* rejudge changed classify-tier items ([a86805a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a86805a21dc6e5781d945ba8b970f7b8cbc05217))
* resolve host dod gate from workflow defaults ([3b2b2cf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b2b2cf2993374a27f62e617545f08d5a7510b09))
* structure the bundled dod gate default ([e24f675](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e24f675ff9d119399c4873cda2ad611c138cda14))

## [0.319.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.318.0...v0.319.0) (2026-11-11)


### Features

* allow proof capture scratch pushes to temporary bare paths ([67af4dc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/67af4dc2c68b810a6f04fc4e82f4555bd2952e87))
* describe bound-ended judgement subjects ([1c75c7f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1c75c7f596c65adb13ca638aec142d19596e6bdb))
* record preflight input-bound outcomes ([3ff0572](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ff05724a1d157fcb3619a7572b1c1cea4b130b4))
* resolve temporary proof capture push remotes ([1f3f731](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1f3f731d3a2eba4770a897330ca46c422a891373))


### Bug Fixes

* avoid early-exiting reader in TERM harness ([067d6ab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/067d6ab1962d1787f17564256295b00b58b454fa))
* compact proof capture git launcher ([02304bf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02304bfa8e49ec93b19cf8d8b16dac38a285d2de))
* enforce preflight input bound ([0cc0761](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0cc07617bf86405c881488cdb6f70653a043479c))
* **fleet-launch:** gate blocked releases before dispatch ([d22a302](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d22a302d1bfd2b2936efa473e84f3f0f75d9f083))
* **fleet-launch:** keep INT and HUP attributed to their own signal ([cc2c687](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cc2c6876e6dfee1a39120b6b32aa657e55debb12))
* **fleet-launch:** prove TERM exits during hold substitutions ([e2b9812](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2b9812b10cdff7a654a0868979f139e20581a3f))
* merge clean-status held pull requests directly ([b680248](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b680248244534c26cb76c93829c338e048be4825))
* refuse overridden proof capture push URLs ([8c59c21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8c59c21cff66462b4c4b9b783ccde9716b629135))
* refuse unsafe proof capture push options ([0517421](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/05174212ecf52fc0936e5a6a47833db908b94333))
* resolve nested relative bare paths in the proof_capture push guard ([f5089c4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f5089c44bd40cb003453a94e0e6ee805bac1ee3e))
* resolve relative bare paths in the proof_capture push guard ([26ba3cc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/26ba3ccb46950aa3de017f67b35c661a1ac60a65))
* **workflow:** count refresh installer sites ([6d198c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6d198c002c9a8ab4702e24d50de6d3aeaf4dd7b2))
* **workflow:** cover groom hook installer argv ([6964732](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/69647324dc72ed2aa7e01c36b582d1397130b606))
* **workflow:** cover synchronized refresh installers ([5879bc7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5879bc7a5f1263aee153b804b2fc190ca3a9c874))
* **workflow:** execute refresh hook installer argv ([54fb86d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/54fb86d6b13efecf4f7f41540b3b8345233fe499))
* **workflow:** fail closed after refresh hook install ([1e380e0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1e380e0be5d5b183e48eb971746f1ead5a4a39cf))

## [0.318.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.317.0...v0.318.0) (2026-11-11)


### Features

* keep the spec-change tier decision across a proof-mode-only Definition of Done edit ([8c79392](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8c793920f1a04ac376a6333aa6a3430c61b03b20))


### Bug Fixes

* grade proof currency at published head ([6dff09a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6dff09aa5e2c516267f55448adc7a1ab01270181))
* identical preserved tree reads as absent whatever the journal attributes ([048e7a9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/048e7a9d95f9288657edf741ce3c127f46e70304))
* ignore equivalent preserved recovery refs ([7425ba7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7425ba7f809ed7efee96c381ece09f3b5d61ae3f))
* keep non-proof-mode sub-headings and Reason lines in the asked-for behaviour statement ([0fb454c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0fb454ca6d558950a16496be6af734555b0a3cd3))
* materialize setup argv words in command nodes (bd-ib-535uvj) ([a8996f4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8996f416b67a4b0a8c19cb8688f1aa1863817af))
* sort bullets under a non-proof-mode sub-heading in the asked-for behaviour statement ([0c7881a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0c7881ae012eb856471f73b238f40c676ffaa6ea))

## [0.317.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.316.1...v0.317.0) (2026-11-11)


### Features

* recovery routing seeds a released item from its current seed ruling ([9959db6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9959db6d915c389b88aea0ed1b4f7136f459a05e))


### Bug Fixes

* a re-entered turn's Green amend through the commit runner amends the open Red under engine checkpoints (bd-ib-gisyvv) ([38c637d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/38c637d783d203042f331cc14ed328845c7be7ed))
* an unmappable ledger comments read holds recovery under seed-ruling-comments ([b56f608](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b56f608d2d2412b382f69061d27c44bfa7fb9095))
* bound janitor refresh repairs ([7c72d77](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7c72d77e9c5fe9f4e6d7c76f3243a49c70874567))
* **fleet-launch:** order case 20e's stub admission before the launcher re-read by rendezvous ([49d602c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/49d602c41fc822ebc4dadbdf7711d177a9c08201))
* **fleet-launch:** report case 20e's admission order on every failure path ([9732f91](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9732f91f7ac1ae5d27c3e0db9f72017a4b6ff0d8))
* **fleet-launch:** synchronize stopped-drive admission test ([30db688](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/30db6884ff0f72807f7ab0c4be30a7231ad6a5d7))
* reconcile-merged --regrade writes the Proof of Done pointer for the pull request it graded ([6b037a1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6b037a193ccc6c3c7be4022b4c3471836820248f))
* reconcile-merged --regrade writes the Proof of Done pointer only after its claim check passes ([02803d3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02803d3d3b3da1c787cf3825ad221fbda447d395))
* refuse a commit run whose message has no authored subject line (bd-ib-7cixf3) ([8023b10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8023b10343c08e20e154757292f834f525e10d7a))
* the committed groom-work-item graph validates on the Petri-era engine (bd-ib-ttrjvj) ([fb63f7a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fb63f7ac86aca81cfef583ddca0aab0b688044bc))

## [0.316.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.316.0...v0.316.1) (2026-11-11)


### Bug Fixes

* keep a verdict a commit run reaches while its settle stop is performed ([82d38b9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/82d38b96d0536e954c755fe3da72c9a4ce68f1d3))
* name a removed assertion alongside an added one in the changed-Definition-of-Done refusal ([57965f3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/57965f308f967d1d5ca030bcbac206b896156ca5))
* refuse resumes after removed Definition-of-Done assertions ([e88e54a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e88e54aabdddd0bcdcc4c08962c82ac7fdc119a6))
* resolve Definition-of-Done references on canonical branch ([9ea02d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9ea02d64dde354a4214b4f36dfc241902fa4d33b))
* stop only a commit run the settle could target ([79210c5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79210c53f4cd889ea31860573229335f31bb7e3e))
* stop timed-out commit settle runs ([98c441e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98c441eee0cf5143126db603348780725cb8e59b))


### Reverts

* bd-ib-dpsiwz setup command nodes, which fail every toolchain-declaring dispatch at run_prepare_2 ([4fadc2a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4fadc2a3910f20f24607bac021eca91ece9ce30b))

## [0.316.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.315.1...v0.316.0) (2026-11-11)


### Features

* **dispatcher:** materialize every overlay prepare step as a graph setup node ([42d7a13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/42d7a133d4792f7cc6b5472a66e6588ae8d17550))
* **dispatcher:** setup steps as explicit run_prepare_N command nodes ([23b044f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/23b044fbd6b7746acfa6cce246dcbdf7aeb4ff8b))
* serialize proof-stage check aggregates ([ce6d4d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ce6d4d602de71eab720b2e1e69d9d508e6e61fda))
* serialize replayed check aggregates ([edfb7cf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/edfb7cfe2756058779b4eddc4395aec9ece0dd06))

## [0.315.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.315.0...v0.315.1) (2026-11-10)


### Bug Fixes

* pack every plain-text dispatch prepare payload gzip+base64 so the collected workflow.toml stays under Fabro's per-file cap (bd-ib-p5e32s) ([77d27cf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/77d27cffc42587502ae324e642fb5b1a258b3932))

## [0.315.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.314.0...v0.315.0) (2026-11-10)


### Features

* collect an ended closed item's runs whichever repository dispatched them ([d5fe0f2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d5fe0f2de522f38bfd08d8cb499dc04629295725))
* **dev-tooling:** balance coverage shards by per-file test duration (bd-ib-eq5ics) ([de8476c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/de8476cfc43773385356fc6f066a45ae954d6802))
* **dev-tooling:** commit a measured per-file duration table that balances the 4 coverage shards (bd-ib-eq5ics) ([0357b72](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0357b729c58f89691922f52180bd72eebce3732a))
* **dev-tooling:** regenerate the coverage shard duration table from one pytest run (bd-ib-eq5ics) ([0d0cede](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0d0cede493c380e5649edc0ce89c5b57e7697249))
* run a sandbox's cross-repository tools from pinned shallow run-from clones ([cfa81a6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cfa81a6b5802ada48e8f77d0e50552b4b8891ccc))


### Bug Fixes

* **fleet-launch:** define item_status and installed_build before the launcher's exit path ([9eb16b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9eb16b1fc00fb1414c5bcd497f73253a87386a64))
* **fleet-launch:** state the slot-wait give-up phrase once in dispatch-dual.sh ([58a5c1e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/58a5c1ebcf92b0f911e7c4202fa23e81ea770501))
* golden-master seed References line resolves to a skeleton H2 ([468015d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/468015d1a9c28da4d4dd6c742525d5fd7c2e1aef))

## [0.314.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.313.0...v0.314.0) (2026-11-10)


### Features

* bound the rider set a rendered goal and the judgement subject carry ([0396272](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0396272beb32cb984206cae512bd30fb4797b38d))
* install the pinned fabro asset for the runner's architecture ([57bfd4a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/57bfd4a2f8ffb7f1fc56dbbd02cd366df82856a3))


### Bug Fixes

* settle restores a merge the engine checkpoint consumed (bd-ib-2deww4) ([db2c17c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db2c17c8f4dd8f79d345fa6d48e10c88fb8b564e))
* survey and complete a rework re-dispatch whose merge wait was handed off ([8fba75d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8fba75d7e5037e274e6ca1a0fc24e8525135d8ad))

## [0.313.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.312.3...v0.313.0) (2026-11-10)


### Features

* delete a closed item's preservation refs from origin ([2577c84](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2577c84aac976dc3df35f08ab34cfc5d0fbc18b4))
* ended-run collection deletes the run's preservation refs before removing it ([11926d1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/11926d11b6786706df8770b003ccca4399210ab9))
* find a verified preservation ref of a run on origin ([5aa4187](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5aa4187c6a686220ab28997e30aa45856850ae2e))
* **needs-attention:** compose journal-recorded holds as hygiene:journal-hold facts ([8558ff3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8558ff3a863ce8a86eab222c9bc402c9e64f483f))
* release a held whole-run wall budget cancel on a verified preservation ref ([c31f0ca](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c31f0ca05ffe354a0717a7f6d2f5a987856ea62c))


### Bug Fixes

* **dispatcher:** name the refresh stage's own cause after a briefless refresh failure ([60a9789](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/60a97890861c278fe49026a598171528297dbe26))
* **needs-attention:** journal-recorded recovery-held and an unreadable journal clear the idle-factory fact ([3f10f76](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f10f767a98b83fdc0df8afecbf8902e76a39f42))

## [0.312.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.312.2...v0.312.3) (2026-11-10)


### Bug Fixes

* a dispatch executing a newer build than the registered install surfaces a finding ([0e67adc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0e67adc89024fa373c86fcedab4e6ee7a4d34b8b))
* re-enter review_fix for the Green of an open Red instead of routing to the janitor ([d8e41d3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d8e41d3f80f782bb97df656348ed5cec44cc5851))
* release-adoption attention items are low urgency and name the adopt step ([845dbdc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/845dbdc5e38954b039f51715dc02fbf77b388e8d))

## [0.312.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.312.1...v0.312.2) (2026-11-10)


### Bug Fixes

* factory proof_verify and review record headers carry a clock-read UTC time ([e19b4a2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e19b4a2c87f8e94bf2544506ce2738614cca67e7))
* recovery routing seeds from the latest run's work-in-progress ref over an earlier run's ref ([1616340](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1616340c74b055c4b9f198cec0142b4558449a7b))
* scope the proof_capture read-only git guard to the run's checkout ([bbc4df3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bbc4df37b4c5922ac212acdef7e158ce2d8ebb4b))
* settle sees a merge a fix turn left in flight when the engine moved HEAD ([1ba749f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ba749f1da38d887ab347fe24d6513321fac40fb))

## [0.312.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.312.0...v0.312.1) (2026-11-10)


### Bug Fixes

* **dev-tooling:** honour a delegated cluster gate pass at pre-push ([9026c6c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9026c6c670e41ab772b0b9df5e7e97328cf41bfd))
* honour negated workflow-edit declarations in the host-only screen ([8ddba27](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ddba27f084a80e8651cce3c5f73e40aa819d8ca))

## [0.312.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.311.1...v0.312.0) (2026-11-10)


### Features

* **incident:** take a local-gate receipt on stdin so it is bounded by the authority, not argv ([5b0474c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5b0474c1d0deedec0ca5a10116fa34a0f77b7ccd))


### Bug Fixes

* bound an incident authority read by a recorded head hint, not the generation count ([2f267b7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2f267b709a676c20056b2eb7f527c3deedb853ee))
* the incident transition writer records the head hint a bounded read starts from ([d090157](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d090157f3b53a5c41fab18d55f34461c3853aa36))
* treat a master-CI run with no aggregate verdict as no verdict ([9965c14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9965c14aac4f5d478f7d8349cec50f472f481628))

## [0.311.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.311.0...v0.311.1) (2026-11-09)


### Bug Fixes

* reconcile-merged resolves a merge-held incident repayment's explicit merged PR on its reserved branch (bd-ib-iwksr3) ([b26c3dc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b26c3dc2decf8ea355e247a7a17a39b45d9a5095))

## [0.311.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.310.0...v0.311.0) (2026-11-09)


### Features

* dispatcher.py seed-ruling records, verifies and refuses an operator's ruled seed ([e096b7a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e096b7aee335227b0518f478e9fcaad8cb04157e))


### Bug Fixes

* a forge 5xx is recognized by its status form, not by a digit run in a path or object id (bd-ib-3d2c5y) ([02d5bac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02d5bac18c57d1d6e364641766381cccfedfff6a))
* a janitor-stage refresh repair republishes over the run's own published head ([fdccf17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fdccf17a6639a1ca06079440273e59f05d1e9a09))
* brief an incident repayment dispatch to remove the incident marker ([ca79256](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca79256c5da60428b26c2fcac9873cad7cc10413))
* classify a run whose sandbox was OOM-killed as permanent and name the kill (bd-ib-jnstxo) ([4c8c8f5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4c8c8f532425b3487877b3cac1cd9bc2d9f1a410))
* count journaled failed-jobs reruns per pull request head across restarts ([35d0a17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35d0a1716bf19bdcd726b74196947e814c281069))
* drop the seed-ruling reading half that belongs to the routing and consumption slices ([ed1c00c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ed1c00c4df353a288f51afe57f5ed6f54641f510))
* **fleet-launch:** accept a launcher that preflighted and exited in Scenario 297 ([b4e52d7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4e52d77308577aead288ab8a6a02332a3746686))
* grade an unremoved incident marker at repayment acceptance ([4867224](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/486722447a674979a211d2082f3f39514854f0d8))
* keep the agent-stage variable out of a commit hook's test suite (bd-ib-cavey4) ([5a2dae2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5a2dae24877bf74d1082036ec223ac3f4217d974))
* name the publishing-run-unobservable measurement on the recovery hold ([711f298](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/711f298802048329d1da7173856f65ffd3813475))
* read a recorded governing-heading verdict in the DoD preflight reading seam ([d31dd8b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d31dd8b9f7584cebf39772735c2fd1679c46d968))
* recovery routing never seeds from an earlier run's ref over a newer run's published head ([8f96a72](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f96a72f2c21f5a49136edab47c01a7ebad3c9b8))
* take a recorded governing-heading verdict in the DoD preflight before judging ([79c7777](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79c7777969cf057a8f26f19846f898ae4b48681f))

## [0.310.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.309.2...v0.310.0) (2026-11-09)


### Features

* record the latest WIP capture of an ended run on the item's ledger ([d2767ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d2767ed530904c83cc1db0df9a4d452d2fc8144f))


### Bug Fixes

* bound the Definition-of-Done judgement subject's referenced headings ([a311c23](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a311c2391dbc0af241941845a0f5200cd4406eea))
* route a fix turn that ends on an open Red back to fix for its Green ([b8a2467](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b8a24670f97d835e51197c2196e6197f81890c32))
* **workflow:** carry the hook output's last lines in an exhausted refusal's needs-human cause (bd-ib-fkd4ve) ([35a9878](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35a987829d1479dca4ea09ab3fe0c429df5a85ba))

## [0.309.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.309.1...v0.309.2) (2026-11-09)


### Bug Fixes

* **workflow:** revert the fail-closed conformance hook reinstall (6f90584d4, 94924cb74, 3c8105661, a4dd76a43) ([36c7b82](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/36c7b82ef336f8443503f158224aed45b04bf3ac))

## [0.309.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.309.0...v0.309.1) (2026-11-09)


### Bug Fixes

* report a commit-msg hook refusal by its failing check, not as a Git refusal (bd-ib-fkd4ve) ([dbd2a19](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dbd2a19cc0d8f94a0d0bb3a6a4cecf2993ce7840))

## [0.309.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.308.0...v0.309.0) (2026-11-09)


### Features

* seed recovery from latest WIP capture ([f780d7f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f780d7f6de1925e5f98dd05475232db991dce919))


### Bug Fixes

* an incident repair whose expedited PR closed unmerged after a failed fast check opens a corrected attempt (bd-ib-elq5ry) ([50b966f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/50b966f987f6c8c64d60cbfc8ef4deb809637352))
* needs-human seed asks every identifier of the latest run ([f1b63a8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f1b63a8b80b101a723398e4af72495d0e52ba358))

## [0.308.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.307.0...v0.308.0) (2026-11-09)


### Features

* **fleet-launch:** stop an impl drive when a hold appears before admission (bd-ib-j6rbdx) ([366462c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/366462c67b74b8f56361357746133868a56634b3))
* reconciliation clears a stale fabro assignee from a ready item (bd-ib-3lbt4o) ([299ac3c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/299ac3cde07a84d1d25d672e2d327868c3519d3b))


### Bug Fixes

* a wait whose process was killed does not refuse later waits ([ce7503d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ce7503d02df0ff85f2aada1f174af9dba6aff015))
* carry each failed target's own output in the refresh-repair brief ([7471853](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7471853a57919877d676ce00a55f71a1330ff6a6))
* condensed spec tree keeps paragraphs naming a command or marker the statement names ([29612c5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/29612c5fca6ecb21c5ed44c47d3b42522925ed3c))
* **dispatcher:** extract the dry-pass claim projection under the LLOC ceiling ([8792b7c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8792b7c940a5c04b362ce01b001cae251aac712e))
* local pre-commit fallback records same-tree evidence after a passing aggregate ([6ed227a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ed227ac0c71a115e64a0d135c365a36ef0891f4))
* refuse a wait on a commit run while another wait on it is open ([cd3e1d8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cd3e1d8b88a506724d5271cd5c478f116901f031))
* settle ends a stranded merge or rebase before the next node ([daced5a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/daced5a42e9b99de963fa9293af71bb58c3bdfe7))
* settle wait telemetry assertions before verdict ([beb40df](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/beb40df20115c84c0dc2effe3d36e56462de464a))
* skip terminal non-CI workflow runs in ancestor lookup ([0992e8c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0992e8c347da9f47b245edb1ced46fe048523dc7))
* source staging reads its own fetched ref, not FETCH_HEAD ([64be426](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/64be42615e57ab8cee3ed33c240feae424d23b3b))

## [0.307.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.306.0...v0.307.0) (2026-11-09)


### Features

* complete a handed-off merge wait from the stranded-claim reconciliation pass ([682fc3d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/682fc3dfaf431fef23f549f754f205a25b8b1e27))
* hand an armed, passing pull request off when the merge wait's poll budget ends ([9b90895](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9b90895048cb31f28fa053e1ba7f1d35a0e1800f))


### Bug Fixes

* **dev-tooling:** make the warm-seed directory overridable so tests never touch the shared cache ([0c38d8b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0c38d8b1d6c273452c070490a7ce625758bb3e38))

## [0.306.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.305.1...v0.306.0) (2026-11-08)


### Features

* **incident:** manage rollback conflicts ([eab42bd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eab42bd059dd39cbd88b2c2371b4bf8d9c95712a))


### Bug Fixes

* consult the ledger claim whenever no earlier run id is named ([0ed0393](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0ed03939fd435db50a7de53b4fdffd3e21419bc7))
* preserve host-record target through reconciliation ([53d6398](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/53d6398eb1d42eeeb511f048575609de173b0a8c))
* recover ledger-named terminal trees ([57e6b06](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/57e6b06255e243e29faaeff1372a84ea4284123e))

## [0.305.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.305.0...v0.305.1) (2026-11-08)


### Bug Fixes

* cover tracks plan edge in groom filing ([21d6749](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21d67496c062f2ead5ed12d7e8bfc1c93d7e71d0))
* preserve plan parent during groom filing ([ddab33f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ddab33f95992d8d67d3e111feb192e4e45a9753f))

## [0.305.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.304.0...v0.305.0) (2026-11-08)


### Features

* direct repair stages to wait once ([e3cef76](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e3cef76b104e0aefc629843092201dc6e39f4783))
* guard pipefail pipeline readers ([ac3158e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac3158e1c990d4565b81f0c33dd396405b1f86cb))
* refuse repeated running commit waits ([1163e81](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1163e81354d741ffe85f196ebc5748475cd81662))


### Bug Fixes

* list each condensation-models export on its own line (Red) ([181abc4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/181abc4d8394abdce4b2354af4be6a7d044500f8))
* retain scenario governing clauses in groom prompts ([13bb54e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/13bb54ec3570990484836778d7d1513d5efd9f3f))

## [0.304.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.303.0...v0.304.0) (2026-11-08)


### Features

* repair hook-refused pre-janitor refresh ([1e91c27](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1e91c27fb4ebf5e0f21cccf4ba056b3fa1d1694d))


### Bug Fixes

* a seeded launch targets its staging base, not an unpublished branch ([7eba833](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7eba833030b1760d004c64ddf55446c71f92a325))
* brief the hook's whole output tail, not only its Failed targets block ([e873845](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e873845b95eb14a35e93ca712737f3cc68aa0611))
* keep the hook's own error lines in the refresh-repair brief ([da72376](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da72376dab1956ccfd4ddd9e2bf173b735df0444))

## [0.303.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.302.0...v0.303.0) (2026-11-08)


### Features

* avoid Fabro source pre-run push ([81fc3a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/81fc3a526278533d533242b9cd55b4e91dcadcf7))
* detect landed preservation refs ([5c08c82](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c08c8205e479385cbd21def12c9c20875edd9ec))
* record an expedited merge and let its first failure reach a corrected attempt (bd-ib-7i2bta) ([b5490de](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b5490deebe2defa9f86439a8b038f8606543531e))
* retry commit refs preservation errors ([0414990](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0414990fd5f68e13816871d5b7bc113cd6738cca))


### Bug Fixes

* preserve published refresh repair ancestry ([9bcd0ca](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9bcd0ca5d3d64b75a8769a491327d10dbde9f987))
* require the exact github.com host for the explicit source target ([de7e38b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/de7e38bc6c7381ab00150aa770ca236790fe9ddd))
* target the selected staging base in the Petri source launch ([19a9419](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/19a94190e536ac2cbdef236f8eaf1b9f7fbc4cc4))

## [0.302.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.301.0...v0.302.0) (2026-11-07)


### Features

* **dispatcher:** measure overtaken arming conflicts ([e5097eb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e5097eb969875d7f002aed00d8b929aeb23eab35))
* reuse drift verdicts for unchanged specs ([bb6714c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb6714c20345e4b40a1d4c2b58df398c9b9626b3))


### Bug Fixes

* carry git_refusal_line only on a non-zero commit after a passing hook ([2ac872b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2ac872be95fd00c19d9b423f471f7785d980f9b9))
* distinguish git refusal after a passing hook ([f94b7ae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f94b7ae54a6d163409723a2edc8cc6ad045e991d))

## [0.301.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.300.0...v0.301.0) (2026-11-07)


### Features

* red ([450b6b0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/450b6b0d4f4053a1060d6e4fbc1908f4f56d4b6d))

## [0.300.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.299.0...v0.300.0) (2026-11-07)


### Features

* **incident:** bind the merged repayment PR as the incident-authority bind-repayment-acceptance action (bd-ib-pqz3nw) ([5264e9b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5264e9b6b1c7082822901b563414563080959dd6))
* **incident:** expose incident completion as the incident-authority complete-incident action (bd-ib-pqz3nw) ([83393b0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/83393b0a8871c5b4db7a6df6f2fcef3005556a2d))

## [0.299.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.298.0...v0.299.0) (2026-11-07)


### Features

* **incident:** every acceptance and closure path requires final normal incident proof (bd-ib-mnny4v) ([73d7925](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/73d7925b263ca9a2209c2b62cc788119cdf8c334))
* **incident:** expose repayment, regression reopen, deferred finding and corrected attempt as incident-authority actions (bd-ib-nabx3u) ([32c688b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/32c688b47175d5bb86f87bf32313f3bb50132b1f))


### Bug Fixes

* refresh the sandbox worktree pack before checks ([e333ac2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e333ac25211b3679ea647680cf05783658ad2c15))

## [0.298.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.297.0...v0.298.0) (2026-11-07)


### Features

* **incident:** a successful incident merge reenters normal factory on the same item (bd-ib-riguvj) ([c433232](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c433232e6d8380dd0448c6216255e66735c7da46))
* **incident:** an attributable regression fences repayment and reopens the same incident (bd-ib-k5teti) ([bc0209a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bc0209a3dc7bb587b9ae887ba4165a50c75a63de))


### Bug Fixes

* classify repeated refresh failures ([e784209](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e784209ae405c3d1f5e14b4e31349171fc944b5e))
* **dispatcher:** reconcile-merged and post-host-record select an incident item's pull request through the chain (bd-ib-xbxmuo) ([01f0062](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/01f00629d97ac9e917e189f738fc412597f14266))
* **incident:** repayment entry releases the incident holder stamp, and a holder stamp is no factory claim (bd-ib-riguvj) ([e7309f7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7309f75be9140ad346bbba7aa50bec5bfa3766c))
* mark inherited-from-the-default-branch fix reasons unverified ([5723490](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5723490a39e7f91cc700c73e09572043313ea905))
* mark unevidenced inherited fix reasons ([e51a88b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e51a88bb57932ef2c4b8c07b21ff2842c34ac462))
* preserve pinned no-progress loop routes ([764d4da](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/764d4da06ea44bb3ce7a35ca07bab3e8bd984d3b))
* stop unchanged fix loops at non-convergence ([f0b2246](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f0b2246d5a43a3acfc4e87365aa09c98610ecc0b))
* verify inherited fix failures against both trees ([7c6d6d2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7c6d6d2c89e61ff3e1243018f97b30a3986ed209))
* **workflow:** clear the fix no-progress marker on a green janitor visit ([f7d2db5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f7d2db582698d8f08f26fb27d4763b1038ac7ff3))

## [0.297.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.296.1...v0.297.0) (2026-11-06)


### Features

* **provenance:** incident provenance exceptions are exact and their normal repayment is audited (bd-ib-y7ryj3) ([f7b1df0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f7b1df0257f0c7c26fd4f83dfbf0c62a35db7b91))


### Bug Fixes

* **fleet-launch:** avoid duplicate snapshot refresh ([c7cb3c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c7cb3c0323911aa9a44dc1de4ac1dead7a3a39f5))

## [0.296.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.296.0...v0.296.1) (2026-11-06)


### Bug Fixes

* **store:** a claim-token takeover follows the chain to an open token and a stand-down leaves the item writable (bd-ib-kseatc) ([dd1eb0e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dd1eb0eadfbe4ceed0f5099f18bea4ac204df2f5))

## [0.296.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.295.3...v0.296.0) (2026-11-06)


### Features

* **incident:** canonical incident entry keeps one item and fences the factory claim (bd-ib-dzbwaq) ([c3a2627](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c3a26273d374f122a8bf5d71abefc6010e3bcc7c))

## [0.295.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.295.2...v0.295.3) (2026-11-06)


### Bug Fixes

* preserve published ancestry during janitor refresh ([d56050d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d56050dc0d34bafb292e67c62028a492141174a0))
* **store:** every operation that closes a work item wins its claim token first (bd-ib-tshx4h) ([9b2de4f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9b2de4fe41b4397d62a64c0bd75cde84897bbb27))

## [0.295.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.295.1...v0.295.2) (2026-11-06)


### Bug Fixes

* **groom:** a refused intake route is reported by groom and release-spec-tier, never discarded (bd-ib-kk4pjr) ([c14e7ef](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c14e7efd1a09884f40e9a7d58f3c560be8ed09dd))
* **valves:** a claim-transition-pending refusal names its remedy (bd-ib-j6hjhz) ([b551e81](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b551e81bcf3b13c4b9a432f058ab76e5a98b94a1))
* **valves:** reject regroom contests the claim token before it reverts (bd-ib-dzb7ux) ([ddd827e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ddd827ee6a9a944a9857086ed04e54a89b191dc7))

## [0.295.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.295.0...v0.295.1) (2026-11-06)


### Bug Fixes

* **dispatcher:** a groom-door claim, a rework re-dispatch, a terminal recovery and the regroom close hold under claim tokens (bd-ib-7uue5s) ([cf303a6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cf303a6b89aa5233a49aaeaca3347ecf892c151c))

## [0.295.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.294.1...v0.295.0) (2026-11-06)


### Features

* **intake:** intake and the human valves win the item's claim token once the cutover key is true (bd-ib-5nkxfz) ([826945a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/826945ac8b2a04938e4dd183c61f63c7c9e19284))

## [0.294.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.294.0...v0.294.1) (2026-11-06)


### Bug Fixes

* **store:** a metadata write outside the claim-token protocol never carries the token key (bd-ib-tlgq3y) ([911d11d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/911d11d4bb17c36985571a7eda7f5cc08af6eca6))

## [0.294.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.293.1...v0.294.0) (2026-11-06)


### Features

* **dispatcher:** every Dispatcher claim write wins the item's claim token once the cutover key is true (bd-ib-7uue5s) ([696528b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/696528b63b27b1849bbfe99962d54ffbb2edfac3))


### Bug Fixes

* restore live amend base before settle ([f56ee86](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f56ee86f27d8e9454d4c4904aa1980d9d0db6b7a))
* restore live amend base only while the commit is in flight ([90bb572](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/90bb57287e4ff34ee2376cff32792ebecf6c4c89))

## [0.293.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.293.0...v0.293.1) (2026-11-06)


### Bug Fixes

* name a first claim token on a reflection finding filed after the cutover (bd-ib-ufot43) ([5771959](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5771959c7c8b10108158a0e78e8ea526a11159a3))
* name a first claim token on every work item created after the cutover (bd-ib-ufot43) ([8c8f250](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8c8f250f5cee610b3ad760425e23dfff92f54b9a))

## [0.293.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.292.0...v0.293.0) (2026-11-06)


### Features

* **dispatcher:** claim-token migration pass and the missing-token attention lane (bd-ib-ngzg63) ([4b2e455](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4b2e455991fa91136f57e0686d44f8a4cd0a0e7b))


### Bug Fixes

* hold claim-token records out of the in-memory client's child enumeration (bd-ib-utwjkf) ([043197e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/043197e224f8f5354b98be7f63096dcac0695675))

## [0.292.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.291.0...v0.292.0) (2026-11-06)


### Features

* **incident:** publish incident genesis through the claim-token conditional close (bd-ib-dzbwaq) ([adc81fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/adc81fbc824485138b305cf388c366aa1f9ce347))

## [0.291.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.290.0...v0.291.0) (2026-11-06)


### Features

* **dispatcher:** claim-token protocol primitive behind dispatcher.claim_tokens (bd-ib-lgwwx7) ([026e115](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/026e115fa3638117d3c1a958d3635c611ea4eb3e))

## [0.290.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.289.0...v0.290.0) (2026-11-05)


### Features

* **fleet-launch:** scope repository holds by launch kind (bd-ib-fa5elg) ([a7e00c2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a7e00c262bc1652f26258010fb3b7ddbe8040951))
* red ([249751f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/249751fdaa0cd81d5e25332b4067b974977db87f))


### Bug Fixes

* **fleet-launch:** preserve factory hold FIFO behavior ([f323dfe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f323dfecdcb8a7179e925884672cbde56c09e4dc))

## [0.289.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.288.0...v0.289.0) (2026-11-05)


### Features

* carry explicit pre-PR incident carrier state and refuse genesis without capability (bd-ib-dzbwaq) ([7a6e626](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7a6e62679a524947804163576656b821625950bf))

## [0.288.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.287.1...v0.288.0) (2026-11-05)


### Features

* red ([c6f6751](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6f6751f9ea44660cde1da02772432d760e8ed83))
* red ([ac3e184](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac3e184d3752bb30cf2e245c509a5348f0eb5b9e))
* red ([576bbb7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/576bbb7324eed6bcfae27c9ec0e7820bc5e12bed))


### Bug Fixes

* restore the single implement node by reverting the v0.287.0 red/green split (bd-ib-yuwftp) ([067118d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/067118d969432fca989541d2f2e63381d2d11d20))

## [0.287.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.287.0...v0.287.1) (2026-11-05)


### Bug Fixes

* order Petri terminal failures by execution ([a5415de](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a5415decc44953afff95981ac002704d40e16435))

## [0.287.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.286.0...v0.287.0) (2026-11-05)


### Features

* read watchdog events through the factory stream ([b365925](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b3659258977e68f67d41edbe85d46d7d50e12631))
* run red, commit_red, green and commit_green in place of the single implement node (bd-ib-yuwftp) ([e7f5ec7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7f5ec757f56453e805997ef2cf01c299ff8ab90))


### Bug Fixes

* keep the launcher's by-id record and journal through the liveness sample ([6ef1203](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ef1203932bd4e49e7c2115cf3b18bfc79832889))
* recognize GitHub 5xx refresh failures ([51efca6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/51efca6e1f5514a2886a6fa179f44fc5f36b1acd))
* retry transient needs human preservation pushes ([3d0edf6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d0edf67cbc274772a9649387c53ae1995b10f57))
* retry transient pr refresh push failures ([1ecef33](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ecef3305a750749fa94c852af3f18c873ef7916))

## [0.286.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.285.0...v0.286.0) (2026-11-04)


### Features

* guide review-fix away from duplicate aggregates ([a37a410](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a37a4103f43cfd46cbffa6545fa95ce8b136385b))


### Bug Fixes

* **fix-prompt:** pin refresh repair to rebase and commit-runner integration ([3dcd8b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3dcd8b19ea2fb80d8b9d3bdc8a88a0bb4af38643))

## [0.285.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.284.0...v0.285.0) (2026-11-04)


### Features

* derive workers from cgroup CPU quota ([da0a075](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da0a07575bfba09b13bfca5465d76dae68ffb8cb))


### Bug Fixes

* **bd-guard:** make the telemetry emit portable to Darwin ([a35bfc5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a35bfc508f63efad03a7bcb0f2749d0147a0e15b))
* clarify Scenario 297 hung-harness diagnostic ([80b2530](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/80b25305326c7de26beadefd8bd15376c13b4b4c))
* make Scenario 297 check slice harness-only ([6fc2dd7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6fc2dd7d3d9d53c782a8fd7407d4061f851bf434))

## [0.284.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.283.0...v0.284.0) (2026-11-04)


### Features

* **incident:** expose conditional authority transitions to installed consumers (bd-ib-dzbwaq) ([6d88e7a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6d88e7ac3f901f8f8acbf4f516f67a75987c5c31))
* persist fenced partial hook receipts before PR creation (bd-ib-dzbwaq) ([85a8ffc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/85a8ffcd8ebb0a6de20730a23444149685d76640))
* read and fence canonical incident attempt authority (bd-ib-dzbwaq) ([5f6e971](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f6e971bcc55737564835f649afd90729b7836cb))
* reconcile-merged --pr selects one of several merged pull requests ([3ddafa5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ddafa58f5eeb1ce9efc15fcadb8bb4aac89c460))
* split Claude cache-write lifetimes ([b896569](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b896569536846c4964ad76f6fc22defa7954b18b))


### Bug Fixes

* **fleet-launch:** read each factory board through one shared snapshot (bd-ib-busjvz) ([f9cf7b7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f9cf7b72ee6e5d1d1a25198dfe92f1352b162807))
* recover immutable hook receipts through canonical lookup (bd-ib-dzbwaq) ([75c45b2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/75c45b2ee2f6661c93d451383af05cda1014c7f9))

## [0.283.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.282.0...v0.283.0) (2026-11-04)


### Features

* **fleet-launch:** cap resume launches ([8f4ab8e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f4ab8ec9cca5de66ba7b7d577f2c4680d03fc03))
* profile every phase from drive launch to Fabro submission (bd-ib-5d5aue) ([d27f109](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d27f10902890f03f6f7578a97bcb5b20526aed3f))
* profile pre-admission dispatch phases (bd-ib-5d5aue) ([933dbd1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/933dbd125466db7745c39e4846e0493a772b1b40))
* relink held spec-tier proposals ([f41f6c8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f41f6c8286a21ad730403ec8e400f5f3f12eb037))


### Bug Fixes

* batch source checkout containment ([a9d2d4e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a9d2d4e647525968cd4704819974fd9d2c167ba2))
* bound the publish_draft push by the time the stage has left and record the over-limit cause ([cf8d048](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cf8d04854fe3dcc07d5c7a7408b6d2e522b02e68))
* **ci:** put the mise shims on PATH for the metadata batch on hosted runners (bd-ib-xghjzh) ([c6600c8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6600c864c40827840e234255f847618f6151da2))
* **dod:** omit filing-time tier records and mechanical findings from the judgement subject and goal ([3cb6900](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3cb6900d73d2343d1c55a1ce175d6bc7f4b76fb8))
* **fleet-launch:** count in-flight markers before the board so a launch listed mid-read is not undercounted (bd-ib-uhcn36) ([218c1e4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/218c1e4be1dc64304f758a0abae65b5fadd30911))
* **fleet-launch:** keep the resume in-flight marker counted until the board lists the run ([69f0ba3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/69f0ba3b8ac75bdda4db8db3dd6072577bdc166c))
* **fleet-launch:** treat an unreadable in-flight directory as at the cap in the resume launcher ([b47c718](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b47c718153e1d7e55d583d3ba163f2cb34838315))
* give every dispatched item its own pre-admission CPU rows (bd-ib-5d5aue) ([16c69f7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/16c69f743a4142926328efeb849aa20fb116ecb1))
* hold invalid factory safety labels at intake ([f493061](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f493061f65c5265d4fe12b9810f71f0f88e5227c))
* name the failing target and a bounded excerpt in an exhausted implement hook refusal cause ([823afb3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/823afb38c027d1716bb015da6d5358ed561f0de9))
* profile resume pre-launch work (bd-ib-5d5aue) ([eeaa2ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eeaa2acbffcbb2873ff9a0f531c9418ea6288f71))
* **prompts:** fix turn leaves a still-running runner commit for fix_commit_settle (bd-ib-oueyxf) ([2ce1d4a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2ce1d4a60d7ca9cb1d7f62d63071f4512a42db5b))
* withhold a slash-leading credential value from the hook-refusal cause excerpt ([86acde3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86acde3e1c146a779f3c754ddbbd76a72906e043))

## [0.282.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.281.3...v0.282.0) (2026-11-03)


### Features

* recover returned terminal work ([6e3e08a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6e3e08ae78c6d8391d3106f96419466d33fc42e0))


### Bug Fixes

* exclude the recapture-cap ending from the returned-terminal recovery release ([adadc0c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/adadc0c4202d1bf96a192e1e0db30c76fa99414f))
* import preflight runner from dispatcher io ([ae66777](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ae66777f203701d5e6061d729d913570b6aed77a))
* isolate Scenario 297 harness coverage ([359c2d1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/359c2d151976e0ea14406dba8ae6d0c4ab86b2c3))
* provision pyright cache before sandbox agents ([ebae012](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ebae012a49e3dc654015eb3a9aeced566970478f))
* reject partial pyright typeshed cache ([40b3966](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/40b39661c17c1ced3c8d9cc023af5ee72a6532fe))
* route preflight judges through configured chain ([10db864](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/10db86445dddfc434522a6774fd3e0e2624e2d22))

## [0.281.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.281.2...v0.281.3) (2026-11-03)


### Bug Fixes

* repair recorded publish hook refusals ([3da03d7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3da03d7bc803f615ccc032b6d504b283c6fffc49))

## [0.281.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.281.1...v0.281.2) (2026-11-03)


### Bug Fixes

* an overdue plan obligation never blocks the plan (bd-ib-ieuz6w) ([7fc01e4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7fc01e4dbd99e32e6096f48820103d95e2dcf9e1))
* preserve-by-reference exports only the stage diffs, not the whole event log (bd-ib-d2qm5d) ([59f71e7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/59f71e7e13ea0981ed1c494d6613b2fdc230c63d))

## [0.281.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.281.0...v0.281.1) (2026-11-03)


### Bug Fixes

* preserve exhausted refresh repairs ([5356b6b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5356b6beb8fe14d8ff421058f286c723aa64e8ae))
* restore exhausted refresh route after rebase ([951a80d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/951a80d98607d336f16049a4151d91412db54bb5))
* synchronize refresh repair publication recipes ([b4566c3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4566c36550c9769ac70d3701cf199c707abc452))

## [0.281.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.280.1...v0.281.0) (2026-11-03)


### Features

* precheck Green amend tests ([bcabe74](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bcabe7405fb1b0563da71474e70eb07e1156d417))
* record tier clause provenance ([6c6a7c9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6c6a7c9f05ed262b687e9e8d4b438b5a08070791))
* reuse tier verdicts by clause provenance ([0bd87fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0bd87fb111e037ecac31d4259e1916043111fc1f))


### Bug Fixes

* cancel stalled runs through the factory server ([49fb52f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/49fb52f39b67e9a6ab2f2a799e49732e9e1c9896))
* clear stale pr refresh reason ([3afaec2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3afaec22b98b0bd7a9299cd72c04b53526dd6dd8))
* do not journal a stall cancel the factory server refused ([550141e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/550141e4063d03f3c696ff6cabcd4dc764870d1e))
* identify recycled commit-runner groups ([1d3e601](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1d3e601a528ce28abeb42670755eebac392adf53))
* keep doc-only amends out of the Green-amend staged phases ([594a51f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/594a51fc5158ec8a00841bdd9e1271540f420ff9))
* read ACP availability evidence through a bounded, compressed state read (bd-ib-fhmpik) ([091e46e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/091e46ee9bf32076cd8205028a05b94ef7dea588))

## [0.280.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.280.0...v0.280.1) (2026-11-03)


### Bug Fixes

* **dispatcher:** surface agent turn timeout cause ([5ec001a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5ec001aab624c591e9ff5154f81e5797322ecc5d))
* prioritize relevant cited spec paragraphs ([51035f1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/51035f1d233d0102ac10b4b2191b11a93654b053))

## [0.280.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.279.0...v0.280.0) (2026-11-03)


### Features

* a verified delegate:&lt;name&gt; press satisfies the human valves under a committed maintainer delegation ([44a8c94](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/44a8c94915b8e89546873d10eb47c41a1910d990))
* relax Codex floor near reset ([eefcf74](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eefcf74018aadecd8e4db1a6291e37970c57841b))


### Bug Fixes

* accept a disposed target detached from its plan ([d433578](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d433578fbd452208c8a9f9eeb9c3e742089f8c72))
* classify non-fast-forward publish refusals ([42116ab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/42116aba9125e5b99b950d049aeb602247c2b585))
* **fleet-launch:** evaluate once before giving up; assert FIFO by bind, not drive order ([e69dced](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e69dced50d3f392d016999424bc837d9f40e68a5))
* **fleet-launch:** handle mutex release observation ([f9ff1f9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f9ff1f90f328b230cf7fe736e2bd4855c0b41004))
* **fleet-launch:** verify each launch releases its mutex ([fe1c55c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fe1c55c99fadacd142dfe11d4f64f885b79afbae))
* honor continuation rulings for expired supersessions ([6442b0c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6442b0c7245fea7bf9bac3a00dc32f8c7b20e203))
* name an unreachable publish origin ([e3ad7b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e3ad7b4e646851cbdaf71de2bd1e69a78166f62b))
* name pre-push refusal targets ([a191d31](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a191d31ffa66e5542033e5889ebf62f8bf5398b5))
* parse multiline pre-push target summaries ([39562d1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/39562d1554f741cd53c323237045be587750258e))
* persist governing-heading clause evidence in the judgement record ([dda8a6e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dda8a6ed2bf917d74d92ad848eaf2e318a985b43))
* read Petri command-node events ([f5724a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f5724a5087f69d45c36ac74ef8a8cae1be8238ac))
* read Petri stall records ([881dd5c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/881dd5c9003c93603caeb2da25eb38c4a60c9cdb))
* refuse a disposed target whose dependencies field is null ([b1762fc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b1762fc6814aba9b2ab2398a413c89a407dde311))
* refuse a disposed target whose plan membership cannot be read ([6956085](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6956085e337fc9ed4aa99f4942abb93a4ba0b628))
* require a stronger term overlap between a governing quote and the asserted behaviour ([b52ce1b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b52ce1ba339a580b8f821152484a4e873f47e2e2))
* require clause evidence for governing headings ([4df0ec9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4df0ec9672b6b87b5895f217b38a33d89037378c))
* route exhausted review fixes to non-convergence ([02c7010](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02c7010b0a9b37d0173d57fd95c1c9bd392b2137))

## [0.279.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.278.0...v0.279.0) (2026-11-03)


### Features

* run recognized hook guards on the project virtualenv ([ba9941a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ba9941a050997c00a76a3e8ff246b970633b3974))

## [0.278.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.277.0...v0.278.0) (2026-11-03)


### Features

* define a shared dispatcher dump timeout ([ef2897e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ef2897e1bad077c339449bcf2786560e43d48aca))
* read live Fabro status without history ([9eb6c37](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9eb6c3753f71845a3cc3951ae68c764a0bca4fea))
* read watchdog events incrementally ([4469d11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4469d1192adb8851c4f312fed766e1a256eefd02))


### Bug Fixes

* pin the moved fabro_port_for_plan docstring ([2092ace](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2092ace0742135826a41a84f02a77b59b1ed108a))
* share the dispatcher fabro dump bound ([b329382](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b329382f597c0f2594e23d128453e877f864123b))

## [0.277.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.276.2...v0.277.0) (2026-11-03)


### Features

* project factory GitHub App declarations ([3561325](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3561325474c8220b0cae98d5c1592b6eeda1f983))


### Bug Fixes

* carry unnamed relevant clauses in part once pinned references fit ([fbf889a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fbf889a152b93e32ed8eeba2cf7dcd698f6ecdba))
* exclude prereleases from plan release tags ([db11e77](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db11e776332955768def080ad9cdbaaac5cb3164))
* pin bare reference lines and keep partial selection beside pinned clauses ([38666cb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/38666cb0b3d5025bbe4cf872ed24adb9aa7421f9))
* pin referenced clauses in condensed spec trees ([c6e5ca8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6e5ca801cdf462f6529dfadf26e1cafcbf0cbf5))
* record the governing-heading receipt at the prompt's headroom-reduced ceiling ([0dc3394](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0dc33941b3f284bffe327e574864dfb060f24e2b))
* serialize factory github_app secret names as TOML strings ([2e66fe9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e66fe94f17fa284ef07967d49acda1630197c3f))

## [0.276.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.276.1...v0.276.2) (2026-11-02)


### Bug Fixes

* route bounded janitor re-entry ([8afbe96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8afbe96f39ee6e0e0f4daf1c1e78688f6816eeb0))

## [0.276.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.276.0...v0.276.1) (2026-11-02)


### Bug Fixes

* release unsupported Codex model candidates ([47addc4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/47addc4f98d595c23286b5d0c2a1c25da80b7f3c))

## [0.276.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.275.0...v0.276.0) (2026-11-02)


### Features

* preserve implement configuration for red and green ([8ed1d37](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ed1d37d826a29f3a6843746cb85db4fc8d2f54a))

## [0.275.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.274.3...v0.275.0) (2026-11-02)


### Features

* admit green ancestor CI evidence ([67cfab3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/67cfab3a23e0b75107cbff6186dd9caf2e32abde))


### Bug Fixes

* fall back to the bounded wait on malformed ancestor-lookup output ([ca0a6ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca0a6edf17b4bcb087cc96eae04c109c7db1d3f7))

## [0.274.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.274.2...v0.274.3) (2026-11-02)


### Bug Fixes

* collect closed ended sandbox runs ([9414dcc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9414dccda394f947af2181fcfbe8a77e4cfed5e0))
* **dispatcher:** scope ended-run collection to the targeted item and journal the rm response ([8ed2ca3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ed2ca3a7ac29c7e10d54a47511f35cea1b016ff))

## [0.274.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.274.1...v0.274.2) (2026-11-02)


### Bug Fixes

* allow numeric Codex compaction limit in fallback nodes ([329186b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/329186bec41a35da82742bbdf54a832162271c49))
* require Codex compaction limits to use config syntax ([c7c736e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c7c736e77950fbed113909f108b218d30e9e7fa7))

## [0.274.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.274.0...v0.274.1) (2026-11-02)


### Bug Fixes

* preserve session identity through credential re-exec ([c42af79](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c42af79d19920f2a13ba4a38d58d92c5b5cfa57f))
* reject unavailable gap check interpreter ([c5a69fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c5a69fb64e7476ee66c15cc9f067c03c2fdab2a4))

## [0.274.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.273.0...v0.274.0) (2026-11-02)


### Features

* clear factory safety holds ([d451219](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d4512195d0cab3a03774d9d2e31cd0d4b1a732bf))


### Bug Fixes

* **dispatcher:** park regraded host proof pending ([10371d7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/10371d7fc347b5e417add935bc4373b8b952ced7))
* **dispatcher:** route regrade park write through lifecycle chokepoint ([f87f78a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f87f78a80415222a7e203c0b026a7f985a3ffc52))

## [0.273.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.272.0...v0.273.0) (2026-11-02)


### Features

* grade publish head before refresh ([58e47d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/58e47d6879842e674267c5a464a9f04264891f54))
* run generic gap checks through their interpreter ([407a470](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/407a4704f46678e8417d57ef0f8a9883b4216f34))


### Bug Fixes

* pin the proof grade to the shared publish-head reader ([d35c5fc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d35c5fc61dc3020db224c4b7a4dceb8e6c0e0ea0))

## [0.272.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.271.0...v0.272.0) (2026-11-02)


### Features

* journal host Claude judgement spend ([5c843b3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c843b30dcf1402940b42c21a5bf87cf2dc528ad))

## [0.271.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.270.0...v0.271.0) (2026-11-01)


### Features

* reuse the canonical coverage verdict ([704a96d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/704a96deddcabf97b8c05091bf344f7a0a38f308))


### Bug Fixes

* standalone check-coverage fails when the suite fails ([210e195](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/210e195f5a1726353d5edb921d9240daeb983a0c))

## [0.270.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.269.0...v0.270.0) (2026-11-01)


### Features

* pin red green handoff prompts ([4868876](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4868876fa0c20189472937b68f97c6442ef68e95))


### Bug Fixes

* cover red green prompt registration ([79f2d07](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79f2d075e1ff5aec89f0daa604d373d1874f8e50))

## [0.269.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.268.0...v0.269.0) (2026-11-01)


### Features

* add Green commit command ([6a20e2b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6a20e2b5bf3e6a31c518bbb9926187ac8c965727))
* add Red commit command ([0fb5b4e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0fb5b4e1f3375d0c440fd478520f2938d08b71b9))


### Bug Fixes

* refuse a Red commit when the red turn changed a product path ([7280b5d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7280b5d37a56419c82fd1ff80b2403e4ba068d00))
* reject Red handoff without a current test ([c6bd6c7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6bd6c78ff5c72d03a1976e8284000117697a686))

## [0.268.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.267.2...v0.268.0) (2026-11-01)


### Features

* **dispatcher:** add drift run command ([9cdb8a7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9cdb8a7e315c1bfb791992f965965a7b688fb384))

## [0.267.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.267.1...v0.267.2) (2026-11-01)


### Bug Fixes

* carry a later oversized relevant section in part, not only the first-ranked one's term set ([8903cdb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8903cdbe53e11d17c5cedcec2c3ea5e5988d64e9))
* retain oversized section after whole selection ([de1518e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/de1518e75091c6bb3fad071ea4e0d929a9522e90))
* retain part of oversized relevant spec sections ([c200980](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c2009805f84886b437a6bec8988b842fb4633111))

## [0.267.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.267.0...v0.267.1) (2026-11-01)


### Bug Fixes

* preserve runner failed targets in replay ([9fbfe0e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9fbfe0ea5a61d1ed77b8b8ff1140d5d6ce364e01))
* retain terminal runner hook refusals ([ad634de](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad634de819215d56c0d3367cf2fc226df1ff79eb))

## [0.267.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.266.2...v0.267.0) (2026-11-01)


### Features

* journal pre-launch CPU phases (bd-ib-5d5aue) ([1659a67](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1659a67e28432c88fe9c2a433ed9814430b9f061))
* measure live descendants in pre-launch CPU profile (bd-ib-5d5aue) ([88fcf66](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/88fcf666c47494902c82f50267ea8a2761eb8d9e))
* profile dispatch launch phases (bd-ib-5d5aue) ([572faf6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/572faf61e981140b39ad0c5019367d3a9b74ada1))


### Bug Fixes

* checkpoint the launch right before the Fabro run is submitted (bd-ib-5d5aue) ([59668c8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/59668c8f29f1abc20b50e0bb8b04a308ccd9ac07))
* close a raising launch phase's pre-launch CPU row (bd-ib-5d5aue) ([ac04330](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac04330013f7f0942e14bc6fa9286fcebfdbbd05))

## [0.266.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.266.1...v0.266.2) (2026-11-01)


### Bug Fixes

* read an absent five-hour window as no five-hour limit ([e7b7eeb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7b7eebd9444bd84600ffc001b1a574cf43ea5ca))

## [0.266.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.266.0...v0.266.1) (2026-11-01)


### Bug Fixes

* put the vendored runtime on the prose bootstrap's import path ([c74e766](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c74e766171dc44fb38b80c4ac89400b81b4ab6d0))

## [0.266.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.265.1...v0.266.0) (2026-11-01)


### Features

* label definition of done judgements ([924d775](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/924d77534547ca2b182281ea057b9ef4230b8826))
* label drift judge subprocesses ([d2a8ef9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d2a8ef9715bb804f6b3f358164a81f4efdab6216))
* label governing heading judgements ([e1a9686](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e1a9686c12a6983c8cf3e483e71d5b5fac32a6f6))


### Bug Fixes

* label groom and tier-gate judgements with their own caller ([35f25b8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35f25b890bcf48ef620fe8b3bcb766991b60e29b))

## [0.265.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.265.0...v0.265.1) (2026-11-01)


### Bug Fixes

* route ordinary script laps without failure ([aab22c3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aab22c33720909a27cc8482dcc06e45fd4c5cd50))

## [0.265.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.9...v0.265.0) (2026-10-31)


### Features

* add classify-tier command ([f687fba](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f687fba75628743df52012bef9bd3b79224fef1f))


### Bug Fixes

* classify-tier reports a standing record and writes nothing on failure ([dce6027](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dce602793480771956d8588212c3c5f3ee658912))
* honor plan continuation rulings for expired writes ([1877691](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1877691b3839c128ddee60dcf1abef7b5a7d0ac3))

## [0.264.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.8...v0.264.9) (2026-10-31)


### Bug Fixes

* isolate the Codex host judgement environment ([88f4915](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/88f4915cbd0f3b59d819ef1bce4926bed62a29f3))
* make host judgement prompts toolless ([95a474a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/95a474a655a26b94498c7d771846092ad08e8114))
* state the configured sandbox capability set to the host judge ([16920d4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/16920d4d119cf4527c73edfae625a6b08f9dffa6))

## [0.264.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.7...v0.264.8) (2026-10-31)


### Bug Fixes

* read verified proof records on plan epics ([f819b14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f819b147f34e76a69755d747217875947eb250fa))

## [0.264.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.6...v0.264.7) (2026-10-31)


### Bug Fixes

* **bd-guard:** prove the detached OTLP emit by ordering, not a wall-clock budget ([3da35b8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3da35b8bde00559ce5b48e1376ec57a044bcee3e))

## [0.264.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.5...v0.264.6) (2026-10-31)


### Bug Fixes

* distinguish missing implement completion field ([a2f64eb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a2f64ebbcf1c94f479b43f9589fb977a17497f3f))
* **implement:** read the completion record whenever the reply carries no field ([370abf7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/370abf774dcb6f835822b94b7c932133774296c5))
* read implement completion from final reply ([4f66ca1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4f66ca1bd360a32f17098698d0c8ecbd4003a132))

## [0.264.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.4...v0.264.5) (2026-10-31)


### Bug Fixes

* **bd-guard:** bound the failed capture-server diagnostic on its startup-bound event, not host speed ([7084564](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7084564e183bc3d1188d31740fe657f3119f06fd))

## [0.264.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.3...v0.264.4) (2026-10-31)


### Bug Fixes

* normalize spec-stated citations ([6ea6ed7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ea6ed77cfb1ed8c1c85e5436fc28b27ff8d864a))
* reask unreadable spec-stated citations ([928d508](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/928d508fe17f447000911a5665047dd519b10a3c))
* refuse unreadable citation targets ([1117e02](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1117e020dea5ead77fda96a820e14a61c85aed8b))

## [0.264.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.2...v0.264.3) (2026-10-31)


### Bug Fixes

* keep stranded claim holds label-free ([9ce1404](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9ce1404b6887629bfd08195a7e034f49f69c406b))
* respect committed admission policy ([2e5c71a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e5c71a742d6372fb2d9900d2c2c15c0342549e9))

## [0.264.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.1...v0.264.2) (2026-10-31)


### Bug Fixes

* cover delayed bd guard capture startup ([f7d713d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f7d713d7e51a830e6fd28e934612f634ee43e392))
* report failed bd guard capture startup ([f7c9992](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f7c99926719bb6cf9d130878823b918b22c36510))

## [0.264.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.264.0...v0.264.1) (2026-10-31)


### Bug Fixes

* release a succeeded run's claim only when its pull request closed unmerged ([f46ce14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f46ce144a84dca68a93ec7fbe4b66ddcf8365bf8))
* rest a failed required-check merge poll ([3df7bdb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3df7bdbddf2a96cc1bda56f9b261e59d159c63ed))

## [0.264.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.263.1...v0.264.0) (2026-10-31)


### Features

* bootstrap prose imports from registered plugin roots ([08833db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/08833dbd834de5c7d76d0e6907b8959218c0e22d))
* report registered plugin currency ([bc902a2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bc902a2e1d264dc1bd105a5091337a1330612a50))
* resolve a governed project's registered plugin root ([473b082](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/473b08279d92c3915d610110b92c8ad7f8e8f441))
* warn at session start when the registered build is stale ([bea0615](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bea06155d2b75e0f7d9746a70eb17b781dbba8fd))

## [0.263.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.263.0...v0.263.1) (2026-10-31)


### Bug Fixes

* restrict host Claude judgement tools ([ed36e57](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ed36e578a08d2fcb63c7ceabce991be537744770))

## [0.263.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.262.4...v0.263.0) (2026-10-31)


### Features

* **dev-tooling:** fail just check when an ACP candidate chain cannot resolve ([e623e2f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e623e2f21534ddc9fa264fef69a488e86fc5d653))

## [0.262.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.262.3...v0.262.4) (2026-10-31)


### Bug Fixes

* **dev-tooling:** the pre-push fall-through forwards the delegated client's SKIP_TARGETS ([a8b5db2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8b5db23b54fbf0a14c4ccfd8b3a79506a45e824))

## [0.262.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.262.2...v0.262.3) (2026-10-31)


### Bug Fixes

* **dispatch:** revert stage script externalization (sandbox prepare step cannot run) ([561c529](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/561c52970c0f94a81071467a65f89ecbba5d24f5))

## [0.262.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.262.1...v0.262.2) (2026-10-31)


### Bug Fixes

* **dispatch:** externalize publication stage scripts ([e944b7a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e944b7a92a7a902bdea41245730ac012661fb19d))

## [0.262.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.262.0...v0.262.1) (2026-10-31)


### Bug Fixes

* constrain host judgement tools ([9114ec7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9114ec7f5295c8dd0a89d3dfcd3f7ce62ed8bf8c))
* isolate Claude judgement home ([c69419f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c69419f8cb3600733973388ffb91fc72489cdd50))

## [0.262.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.261.1...v0.262.0) (2026-10-30)


### Features

* **dispatcher:** rank the whole injected slot pool for session-headroom admission ([22c506b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/22c506be0853a4b9d097cffad305a2806111ffd7))


### Bug Fixes

* **dispatch:** revert stage script prepare block (workflow.toml over Fabro 512 KiB) ([21a1065](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21a10653ef899cb874195ce1e35aa1a1c1ae8cc4))

## [0.261.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.261.0...v0.261.1) (2026-10-30)


### Bug Fixes

* keep the scripted publication stages' bodies out of the agent prompt ([8aa9009](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8aa9009896476820ae3ad534fcea4cd8bdc54406))
* scope the Claude Stop hook's session-wait check to the stopping session ([1bb539e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1bb539e3fb1169500c7ab645ee290f48a20ec178))

## [0.261.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.260.2...v0.261.0) (2026-10-30)


### Features

* a Claude Stop hook runs the host session-wait check before a turn ends ([b79f4e8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b79f4e878f567987255c4dc94be675f10bef5638))
* the host check summary lists each wait mismatch distinctly ([f5a5d5d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f5a5d5d0faa51a224c6d669d253f079ece6fb4ba))
* the host check verifies launch obligations and recovery coverage with no wait ([fd315ef](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fd315efd0e3555115d00a93fbd984676ca4381d5))


### Bug Fixes

* an acknowledged completed wait leaves the host check healthy ([8660e66](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8660e66a5a5b4347f287cbcda45cb21457d53415))

## [0.260.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.260.1...v0.260.2) (2026-10-30)


### Bug Fixes

* embed the Dispatcher's stderr tail in drive's Markdown summary ([598987a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/598987a2c6419d7d1b5841da149cb6e8c32f3b91))

## [0.260.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.260.0...v0.260.1) (2026-10-29)


### Bug Fixes

* skip and report a malformed plan timeline comment instead of raising ([1ace007](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ace007b395dcb2fc5c6624b8ffbc91b7d2a1f65))

## [0.260.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.259.1...v0.260.0) (2026-10-29)


### Features

* admit the session wait and recovery vocabulary through the receiver seam ([3b01523](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b0152367d209d8f9e29390398ea8008c2460156))
* export host-session wait and recovery events through a bounded exporter ([20ad13d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/20ad13dbbb50b2042e4dbf2608658fe3ab7ec3b8))
* publish obligation registration and recovery transitions as typed events ([c5bda93](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c5bda9370f96d4675fc8787b6ae31f8ad2bdc580))
* publish wait lifecycle and inventory events with typed measurements ([bb33ddc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb33ddca066a9189e0dadad77a3d90868bf4d875))

## [0.259.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.259.0...v0.259.1) (2026-10-29)


### Bug Fixes

* FakeBeadsClient.children matches the real immediate-child surface ([17e54b9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/17e54b98ca8400134be37157834bb8edd0dfda2b))

## [0.259.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.258.6...v0.259.0) (2026-10-29)


### Features

* classify a refusal booked as a successful turn from the attempt's output ([cc3c978](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cc3c9785f4d6afc8f0a1cf9567883977e5306bc7))
* map the codex-acp capacity refusal as a turn.final_output signature ([86f120b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86f120bf6dd8945eb9f9df1c66fb2c423519ee2f))
* release a run whose terminal turn was a provider refusal booked as success ([9f5ff5f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9f5ff5fbbf08341f4c5885bf0376d91688425eca))


### Bug Fixes

* do not retire a candidate hold on a refusal booked as a successful turn ([c386920](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c38692083efe8b3858196057b1234c43fed684c8))

## [0.258.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.258.5...v0.258.6) (2026-10-29)


### Bug Fixes

* **groom:** mint cross-repo slice ids with the target tenant prefix and resolve their dependencies ([a2be7c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a2be7c07a660de5f2e7b5bcc4b06a19ef947a113))

## [0.258.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.258.4...v0.258.5) (2026-10-29)


### Bug Fixes

* inspect each run once per factory in a dispatch pass (bd-ib-6bbcda) ([7b221f6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7b221f6dccae71e54fba4312908e6be4d8e44ff1))
* parse the dispatch journal once per dispatch pass (bd-ib-6bbcda) ([87b452d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/87b452dad95d8a6fe0f93ca004bb2ee57d849077))

## [0.258.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.258.3...v0.258.4) (2026-10-29)


### Bug Fixes

* default_fabro_bin falls back when the home probe raises OSError ([1ff9d9a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ff9d9af150dc7dee12640ea2f65e3a07843c08c))

## [0.258.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.258.2...v0.258.3) (2026-10-29)


### Bug Fixes

* pin the proof_verify fidelity recapture route and the fix work order ([11793ff](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/11793ff144c6dd3a2a90939ac534b8230487a0c3))

## [0.258.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.258.1...v0.258.2) (2026-10-29)


### Bug Fixes

* approve admits a pending-approval item whose admission policy was flipped to auto ([b6e67f6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b6e67f609ee3312a0d7cf5d3c1f98e10dab4e98a))

## [0.258.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.258.0...v0.258.1) (2026-10-29)


### Bug Fixes

* post-host-record regrades a rework-pending item instead of driving the refused plain valve ([5591e96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5591e961ee232734c7a25586cd9a75c251bcfe9f))

## [0.258.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.257.1...v0.258.0) (2026-10-29)


### Features

* name a node-timeout cut, its commit runs and any hook run in the needs-human cause ([09b9bc0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09b9bc00b2c36c95e1dfe127198ebbeb1b9f0b75))
* stop and name the commit runs and hook runs a node-timeout cut leaves behind ([02ee843](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02ee843861d7d5b8d27132c77c9a79f962191b91))


### Bug Fixes

* factory goal boundary text routes workflow changes to the attended host session ([621137a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/621137a9e9397ddc87f64c10ce9f39f7d6c18323))
* mark the item's own Definition of Done in the rendered goal ([97894f4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/97894f4d7bfd1e466454390757da5d40f884de49))
* read a plain-string rawOutput when naming a cut stage's commit runs ([02a45bd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02a45bda9de03e78b0608f26ea32c501fb307ec7))

## [0.257.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.257.0...v0.257.1) (2026-10-29)


### Bug Fixes

* close-work-item accepts a --resolution for non-completion closures ([ffd86b0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ffd86b09e9d227f2c4da79a59d886914d3eca5d0))
* implement prose snippet calls materialize_work_items by keyword ([3324a87](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3324a87a09fbe38d620f2ee8ee512d348d3978c6))

## [0.257.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.13...v0.257.0) (2026-10-29)


### Features

* map the Claude weekly-limit refusal as a measured provider-limit form ([d89d716](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d89d716469698d869abf9739812faedc853d3e09))

## [0.256.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.12...v0.256.13) (2026-10-29)


### Bug Fixes

* read the dispatch journal incrementally from the last offset ([dbdff5c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dbdff5c6c7617bd4592e5a156f84e6bcaabf436f))
* route every dispatch-journal reader through the incremental tail reader ([02e0fd0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02e0fd0c0a0b020c87d3389ba6e2f7732371e6bb))

## [0.256.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.11...v0.256.12) (2026-10-29)


### Bug Fixes

* issue the availability-evidence per-run inspect reads concurrently (red) ([152d13d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/152d13de0dd03b866a58ad72de0515fd0fc68ef2))

## [0.256.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.10...v0.256.11) (2026-10-29)


### Bug Fixes

* read workflow pins from one snapshot in the criteria wall ([2354740](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/23547403d4b9c3b381ee25f4ced47d2c8cdc3d8c))

## [0.256.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.9...v0.256.10) (2026-10-29)


### Bug Fixes

* refuse a host record for an item whose own dispatches merged no pull request ([e6c76bf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e6c76bf4aad943ab8c149e471c0b14b134d270f3))

## [0.256.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.8...v0.256.9) (2026-10-29)


### Bug Fixes

* **dispatcher:** grade a factory assertion from a newer not_reproduced record ([e853b43](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e853b43c48c65fa5c8dbd194e6a97f6f6e41d085))
* **dispatcher:** report a captured-only factory assertion as unobserved naming the record and the resume arm ([2e7e456](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e7e4563f4c03c174203501df0f0574142cedc5b))
* **dispatcher:** write the Proof of Done pointer when a host replay is the only counting record ([a29f027](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a29f0272566452785b904607311e8a7838242632))

## [0.256.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.7...v0.256.8) (2026-10-29)


### Bug Fixes

* inspect the remaining runs of one reconcile pass concurrently under a named worker bound ([7a841db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7a841db3ed49ba8ad66b7e73aed2e42fba501d2c))
* place a plan carrier only in the tenant that holds it ([9cd7aa4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9cd7aa414ca6f9706ffb1113cd9a951d29e07136))
* read a terminal run's ACP-selection outcomes once per run, not on every reconcile pass ([1e72563](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1e725637175149ed21599979b13959dc81f17d3f))

## [0.256.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.6...v0.256.7) (2026-10-29)


### Bug Fixes

* provision the janitor's livespec core outside the adopter's checkout ([59b441d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/59b441df8572edf1a8c5938876e2f78f970b41d2))

## [0.256.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.5...v0.256.6) (2026-10-29)


### Bug Fixes

* end a dod_gate turn that mutates the sandbox at needs-human ([0f744fc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0f744fce36c6d91fdf41fc7e61eecef59b2964d1))

## [0.256.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.4...v0.256.5) (2026-10-29)


### Bug Fixes

* **dispatcher:** name a remedy that changes an active item in the resume refusal ([bae6232](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bae62325459b5188b0889d254307a4a2f2635a01))
* **dispatcher:** rest an exhausted merge wait on an open pull request for resume ([99fab09](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/99fab09d0faed718395ace0777d06c610ad459ef))

## [0.256.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.3...v0.256.4) (2026-10-29)


### Bug Fixes

* wait out a fix turn's live commit run before the janitor validates the tree ([2c9f905](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c9f905e1db0e4c2f546121801258ebbfc09f4a5))

## [0.256.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.2...v0.256.3) (2026-10-29)


### Bug Fixes

* **dispatcher:** fail a merge wait fast on a failed required check read from the forge ([1b4a7b7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1b4a7b7e130c530dd8bf194b2b324ae70a116189))

## [0.256.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.1...v0.256.2) (2026-10-29)


### Bug Fixes

* journal an authentication-rejected confirmation turn as an authentication failure ([c6d9141](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6d9141ef60afa5bdc550ff8e81c782712c98198))
* project the dispatch worker credential into the availability confirmation turn ([5590e08](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5590e08b62a5b6bd167de9ecb2256a14f8539500))

## [0.256.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.256.0...v0.256.1) (2026-10-29)


### Bug Fixes

* tell the spec-change-tier judgement a configuration bullet is not unratified behaviour ([ae21562](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ae21562c0386b0125403a49c399c12e11f545bcb))

## [0.256.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.255.1...v0.256.0) (2026-10-29)


### Features

* **dispatcher:** merge declared refresh records ([fbadbf5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fbadbf57c7c5c5f108ac9fceea559b8f491034a7))

## [0.255.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.255.0...v0.255.1) (2026-10-29)


### Bug Fixes

* run the owed availability confirmation turn during admission ([9a11020](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a1102006d2d507bf13226d4d28140863b029a0f))

## [0.255.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.254.3...v0.255.0) (2026-10-28)


### Features

* **dispatcher:** classify the tier once per cadence point, and record a miss ([d60fac6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d60fac66449769a0e3e8da06ac01d4f7798509f9))
* **dispatcher:** decide the spec-change tier by the spec-stated judgement ([70c89ca](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/70c89ca391541ffd60630102946d87ec63d461c4))
* **dispatcher:** hold a filed spec-change-tier item out of ready ([1a5ebb3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1a5ebb3a88452bfbc9b45682b2a4410fccae1ec3))
* **dispatcher:** hold a spec-change-tier item until its topic ratifies ([94ce6b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/94ce6b4878b62dabf510a1655b95d2d4236223a0))
* **dispatcher:** record a human attestation of the clause that states a held item ([2b5bcd4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2b5bcd4679c69a38e4ec9691d586b5b75350fa7c))
* **dispatcher:** refuse a held spec-change-tier dispatch with exit 5 ([54ccfce](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/54ccfce8279e22558d78130130e682ed90b7dbd9))
* **dispatcher:** release a misjudged spec-change-tier hold through a human valve ([da19947](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da199477856e43f0f0666b023f1cd91c60eab6f9))
* **groom:** decide a drafted slice's tier by the judgement, not the draft ([6755e2f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6755e2f202a4998e3563c9483c5aae5644e0c1dd))


### Bug Fixes

* **dispatcher:** accept a bare-word classification reply from the shared judge chain ([e446051](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e44605109604e5bb5b0f965ff1d23d54eb61b53f))
* **dispatcher:** correct the wall's account of the spec-change-tier row ([81dab6d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/81dab6d0fc93dfb853b2d0cbc09e86325424618d))
* **dispatcher:** dispose a plan child by the recorded tier, failing closed ([85c8615](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/85c86154f4ef1da5af87ef9ed7bb7d766585a281))
* **dispatcher:** stop reading the spec-change tier off spec_commitment_hint ([29a0e82](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/29a0e826e244031bfab62f34dbfaee9d42290a9b))
* **dispatcher:** the drain re-judges a ratified spec-change hold recorded against an older spec ([208463f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/208463fb54a04913e096ba2644eacb9b675630f2))
* **tests:** reconcile Scenario 206 coverage debt ([03a28cf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/03a28cf6dc25bf1c631ee3772f3250ce0c39f889))

## [0.254.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.254.2...v0.254.3) (2026-10-28)


### Bug Fixes

* **needs-attention:** read DoD verdict comments only for items a judgement was recorded against ([b0667e2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b0667e2ceb4b5f32dc705b77aac175d75fe6005c))
* **needs-attention:** stamp the judgement marker on a reused verdict and fail soft on its write ([017b858](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/017b858ab21b0d7ecb43621763b9fdd179b55b6e))

## [0.254.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.254.1...v0.254.2) (2026-10-28)


### Bug Fixes

* run the session-headroom admission screen before the expensive pre-dispatch rows ([145339b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/145339bc8ce649ee61f50d2bdc1c92e7fc9288ec))

## [0.254.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.254.0...v0.254.1) (2026-10-28)


### Bug Fixes

* **dispatcher:** rest a recapture-exhausted run at needs-human instead of bouncing it to backlog ([8bc44a7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8bc44a77d19f9563ba9e2159521242c180824046))
* **workflow:** name the recapture cap when recapture exhaustion ends the run at non_converged ([98eb15e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98eb15ef9b151f7bd8a674cc7214490025395e03))

## [0.254.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.253.4...v0.254.0) (2026-10-28)


### Features

* commit runner settle operation waits out every live commit run ([2b2c55a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2b2c55a9dc05e3a60eebd825bf8f3ab5a57eb329))

## [0.253.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.253.3...v0.253.4) (2026-10-28)


### Bug Fixes

* refuse a refused --acp-node override before the claim ([6dc933d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6dc933dfed5c006c82b043cbb6287fc1a77c3db5))

## [0.253.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.253.2...v0.253.3) (2026-10-28)


### Bug Fixes

* refuse branch edits and whole-suite checks in the review turn ([06ba51e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/06ba51e087a505052693779541033f5ab2ce48cc))

## [0.253.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.253.1...v0.253.2) (2026-10-28)


### Bug Fixes

* carry prepare-step payloads in step env, not the compact-preamble script ([3790b0d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3790b0d9f3f99ae9d2614e3ff82a952431da4afc))

## [0.253.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.253.0...v0.253.1) (2026-10-28)


### Bug Fixes

* isolate host judgement candidates without breaking the Codex leg ([e501307](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e501307e4f541bdec55757be9b8e67e22f8236aa))

## [0.253.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.252.0...v0.253.0) (2026-10-28)


### Features

* **dispatcher:** agent stages cannot publish through the gh wrapper or push_origin ([8b370e0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8b370e0f0513964f4859187ce60b5a41077b4939))


### Bug Fixes

* refuse implicit-POST and unreadable gh api publication in agent stages ([943ecfc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/943ecfca0069426146c877eeada538cf97d39ad4))

## [0.252.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.251.2...v0.252.0) (2026-10-28)


### Features

* **dod-judgement:** a host judgement record names each candidate the chain ran ([82820d9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/82820d969beed1e3da4cb0730c0467d4e9b141c5))

## [0.251.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.251.1...v0.251.2) (2026-10-28)


### Bug Fixes

* **dev-tooling:** record a scoped green verdict when the janitor skips targets ([e0327e8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e0327e89ea23ee6e1fb4c788d2121a2ebc66b9f6))

## [0.251.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.251.0...v0.251.1) (2026-10-28)


### Bug Fixes

* bound a host Definition-of-Done judgement's total model input ([ca2a704](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca2a70404cad951800041de8a754c3c5d41796ab))

## [0.251.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.250.0...v0.251.0) (2026-10-28)


### Features

* add factory-addressed run reader (dispatcher inspect --factory) ([a828272](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a828272315186a0e46cd505e7dc04be66ad9c876))

## [0.250.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.249.2...v0.250.0) (2026-10-28)


### Features

* admit factory-safe implementation and disposed plan-obligation supersession ([ed24df8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ed24df887593e2155e2799cae91d5d3403a1c31e))


### Bug Fixes

* a factory-safe implementation supersession names no open carrier ([71887f0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/71887f03b75843d6236cd1296c0d28bf785061d7))

## [0.249.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.249.1...v0.249.2) (2026-10-28)


### Bug Fixes

* a nested agent session publishes under its own session id ([f1d37e0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f1d37e0c22fc2d180c46558d90f3d9cc4c79ad6c))

## [0.249.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.249.0...v0.249.1) (2026-10-28)


### Bug Fixes

* judge a landed publication against the default tip and let verify_pr accept it ([d239325](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d239325187ca6acbbe0766e5310d6714876f586c))
* re-ask the landed-publication check when draft creation is refused ([dc4e203](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dc4e2034ea406cf89d0af097179c6de79394b715))
* require a full object name for the merge commit of a landed publication ([59e4461](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/59e4461e233deb3f304c7155b900a2a7ca90c294))
* route a pull request merged before its refresh to the merged-reconcile ending ([5d4c379](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5d4c379f876a1a44dccb459ff99751f64162853a))
* take the landed-publication ending only for a pull request the item's dispatch records name ([4ee4d2a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4ee4d2a4a0b4fe06772fe2785fc485061f2e1db5))

## [0.249.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.248.1...v0.249.0) (2026-10-28)


### Features

* key the Definition-of-Done subject on governing clause provenance ([00d3c3f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/00d3c3f2cc009eb1222938e0804eb2c345138787))

## [0.248.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.248.0...v0.248.1) (2026-10-28)


### Bug Fixes

* **workflow:** pr_refresh counts only conflicting, gate-failing or conflict-entered refreshes and refreshes cleanly once ([b313804](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b3138048aae0f6900ddc31ff73f8cbb3f831cb42))

## [0.248.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.247.2...v0.248.0) (2026-10-28)


### Features

* admission skips a Codex candidate whose window projects exhaustion ([b9aa298](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b9aa298d67baef7b29ce98901ac7354641ab62eb))
* journal each Codex headroom assessment beside the Claude records ([cf05b97](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cf05b97499249f5d36da523436c8ea5c2b84a970))
* name a Codex headroom skip in the per-node selection record ([b5bed2c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b5bed2ce93bd363a434e0a5ccd11f8d9206a7e5b))

## [0.247.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.247.1...v0.247.2) (2026-10-28)


### Bug Fixes

* render the captured governing scenario on a host_verified replay ([3d897cc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d897cc7ff71f51a89261320cc7ffe442b2115f1))

## [0.247.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.247.0...v0.247.1) (2026-10-28)


### Bug Fixes

* pass every ledger comment body to bd through a file, not the argv (bd-ib-jiwoij) ([68cb3d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/68cb3d610e4cd63fe21ee0d93b34027866d79e6b))

## [0.247.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.246.0...v0.247.0) (2026-10-28)


### Features

* project selected implement adapter ([ae9a80b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ae9a80b1b9af17fb329f2e55ca945538693d1dd6))
* record selected ACP agent ([c6438d0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6438d0cbafd3330e3c7b50391ed4db553e28c58))

## [0.246.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.245.0...v0.246.0) (2026-10-28)


### Features

* **reflector:** use governed ACP candidates ([1e8da4a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1e8da4a1dde8a187cc5f7bff1efa5a68d90f9318))

## [0.245.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.244.0...v0.245.0) (2026-10-27)


### Features

* require pinning tests with prompt edits ([88b4e7a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/88b4e7a8034f9d91da620b9eb165537cdc6a4750))
* require review-fix single-file Red ([8f5186b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f5186b19c0119ec8bf02ea80386aaeb092db06c))
* require touched tests before Green ([6661458](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/66614580ca2fad7b8b69da548a8425b8960a4004))

## [0.244.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.22...v0.244.0) (2026-10-27)


### Features

* preserve governing clause multiplicity ([b1bfb67](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b1bfb6712e7d3a43316a69877e8a510ced2dc420))
* reuse governing heading verdicts ([58493c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/58493c0012e538c418fde5db036c75ef764cca35))


### Bug Fixes

* preserve exact selected clause provenance ([077e460](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/077e460e4faf617b0440511182918df58fa7babc))
* record a partial verdict's generalization target as a named clause (bd-ib-k5qp5z) ([ddba368](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ddba368754985a9fae724a63e810af323c08352b))
* reuse a governing-heading verdict only on provenance it can compare (bd-ib-k5qp5z) ([ff59d17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ff59d174f5ec17e9c846fed9df5a8441cecf523c))

## [0.243.22](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.21...v0.243.22) (2026-10-27)


### Bug Fixes

* require H2 markers in Definition-of-Done references ([4b242f1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4b242f140e5598f131ac50e374025ac2e7ce7a12))

## [0.243.21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.20...v0.243.21) (2026-10-27)


### Bug Fixes

* preserve proof-mode criteria layout ([43bf679](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/43bf6790e46ae3139da7e4900be4365a50300857))

## [0.243.20](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.19...v0.243.20) (2026-10-27)


### Bug Fixes

* avoid inspect for recorded needs-human accounts ([f6e42fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f6e42faabeddb0020d9e0d9b83ddb9bc0233911f))
* **proof:** clarify direct evidence and publication pass-through ([5c07c4e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c07c4ef8c4ee4b8e7039b3ba661564a3d29aa8d))
* **proof:** reject suite-only evidence before publication ([ab447db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab447dbd7d0fe68c3f18dbcbb8ed2f96634c954f))

## [0.243.19](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.18...v0.243.19) (2026-10-27)


### Bug Fixes

* restore Codex-first host judges by reverting bd-ib-w4hqe2's judge isolation ([492f211](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/492f21101f1efaad6cb2756bee019d42d1429334))

## [0.243.18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.17...v0.243.18) (2026-10-27)


### Bug Fixes

* isolate host judgement candidates ([a0f6307](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a0f6307e9097c969b3f154d849e6151a045de601))

## [0.243.17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.16...v0.243.17) (2026-10-27)


### Bug Fixes

* **dispatcher:** cover dot-safe workflow payload names ([860563f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/860563ff598239c3642a94a598fcd1969e7acdb4))

## [0.243.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.15...v0.243.16) (2026-10-27)


### Bug Fixes

* accept partial governing-heading verdicts ([62a2632](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/62a263267c6d0f924409230cfaadee29763d25ac))

## [0.243.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.14...v0.243.15) (2026-10-27)


### Bug Fixes

* stop reconcile cleanup from invoking drift ([7850e57](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7850e57e792fa64fcadb734996d483251930b109))

## [0.243.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.13...v0.243.14) (2026-10-27)


### Bug Fixes

* host judges carry the resolved adapter settings (bd-ib-mfzvdl) ([d065685](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d0656857d1904622c5af15584f01edfd4aebeb28))
* route host DoD judge through configured ACP chain ([d3cad57](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d3cad57d017c86b395bfd1f26ffe6ee5d4c1dbc4))

## [0.243.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.12...v0.243.13) (2026-10-27)


### Bug Fixes

* **dispatcher:** commit through a detached sandbox runner and read its verdict from the runner's report ([4b1cd76](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4b1cd7632ecb2705f52049dc5641befa6b09f89f))

## [0.243.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.11...v0.243.12) (2026-10-27)


### Bug Fixes

* **dispatcher:** drop origin/HEAD from the source preflight's origin-ref inventory in git's bare short form ([d1d9800](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d1d98004d2a798603dc844b708d98b56a9b1c468))

## [0.243.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.10...v0.243.11) (2026-10-27)


### Bug Fixes

* bound spec judgement prompts ([7a1148c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7a1148cca366a1c46f86e73e9a8a32d8bfcef1e9))

## [0.243.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.9...v0.243.10) (2026-10-27)


### Bug Fixes

* carry result tenant credential wrapper ([704d27c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/704d27c5e4951a5e91c1c83b9fa5fe0d0fa1d767))
* execute result reads through target wrapper ([aa5d3e8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aa5d3e8c96b17cdfeeef0cf08bacd5c599d8d50a))
* name unavailable target wrapper ([ebae152](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ebae1527f13abcce2318e0383c60f679652c8980))

## [0.243.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.8...v0.243.9) (2026-10-26)


### Bug Fixes

* hold wall budget on failed dump ([7e12747](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7e12747c4d16c7782bd0dfc2a6e302c81d177fbc))

## [0.243.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.7...v0.243.8) (2026-10-26)


### Bug Fixes

* project four test workers into harness overlays ([1ddc932](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ddc932fa6e8c7420b5b7e70dbb7dfc2ae3a73e8))

## [0.243.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.6...v0.243.7) (2026-10-26)


### Bug Fixes

* recapture accepted proof-record findings ([a3d291c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a3d291cb6d262947c2c6aeedd4bb046871946d15))

## [0.243.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.5...v0.243.6) (2026-10-26)


### Bug Fixes

* normalize idle-slot audit tenant cache keys ([d3c79ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d3c79ed0d946d480da2985de62ce55d2abc87d00))
* reuse idle-slot audit tenant reads ([ebde488](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ebde4880980cf4cee31bc7f205bbbf7c5da62c66))

## [0.243.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.4...v0.243.5) (2026-10-26)


### Bug Fixes

* type preflight judge failures ([5a9253e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5a9253eb06bccd89f72d02179a6f4d7b53c56bda))

## [0.243.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.3...v0.243.4) (2026-10-25)


### Bug Fixes

* bound successful source ref audit payload ([3394318](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3394318f83a6e31f64e6e4e36ac36e7b8159c407))

## [0.243.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.2...v0.243.3) (2026-10-25)


### Bug Fixes

* rank merged PR resolution candidates ([d3f75a1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d3f75a14b0c463a4a78b913cc12f166a1e89967d))

## [0.243.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.1...v0.243.2) (2026-10-25)


### Bug Fixes

* **needs-attention:** read run attribution and dispatch factories once per snapshot (bd-ib-tzbdd3) ([6055d62](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6055d626c2629ab639236ec8297bf758f3554596))

## [0.243.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.243.0...v0.243.1) (2026-10-25)


### Bug Fixes

* **needs-attention:** fail soft on a malformed plan-timeline comment and on a missing held-drift anchor (bd-ib-xbll72, bd-ib-m2fb2g) ([657a9d0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/657a9d0dfa177043af06e235478a442ee0248baf))

## [0.243.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.242.4...v0.243.0) (2026-10-25)


### Features

* hold a Definition of Done on a governing-heading omission only when nothing cited governs ([9072f7f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9072f7faf2de97720b601be1da33a5935240857c))

## [0.242.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.242.3...v0.242.4) (2026-10-25)


### Bug Fixes

* carry a verified proof forward across a refresh that brings in only release bookkeeping ([a2b90fe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a2b90fe2f1af690986b5e50b5fb24805245116b3))

## [0.242.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.242.2...v0.242.3) (2026-10-25)


### Bug Fixes

* preserve fresh handoff pointer on resume ([70c39f3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/70c39f3e994dda0415dd4a163c07fe1053970409))
* skip factory-safety children on plan resume ([01b9674](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/01b9674cbfd4dd8a3a19ca8734904aa469f26c83))

## [0.242.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.242.1...v0.242.2) (2026-10-25)


### Bug Fixes

* fold the model-fallback warning ledger once per reconcile pass (bd-ib-6bbcda) ([38fbf87](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/38fbf870855968fc7384cb85a2b24a5f02014596))

## [0.242.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.242.0...v0.242.1) (2026-10-25)


### Bug Fixes

* **dispatcher:** reconcile-merged closes a merged, locally built item resting at pending-approval or ready (bd-ib-acxptq) ([0568274](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/056827494dd799e8b71e63b17f5e0519f518d2c7))

## [0.242.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.241.6...v0.242.0) (2026-10-25)


### Features

* **workflow:** re-enter implement after every incomplete turn while its retry budget remains ([5cab31e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5cab31e4272b6bff28676dbf650eddb1f2effc4c))


### Bug Fixes

* release a Petri-era needs-human ending on the routing stage's provider-limit failure (bd-ib-3jboeo) ([d0674cc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d0674cc2daedd7595a6999585693b2608f579dac))

## [0.241.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.241.5...v0.241.6) (2026-10-25)


### Bug Fixes

* **dispatcher:** name the hook's recorded verdict on a needs-human ending after a refused commit ([db389fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db389fbe66e254e0de759bdc8d0949e66767683f))

## [0.241.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.241.4...v0.241.5) (2026-10-25)


### Bug Fixes

* carry a verified proof forward across a non-overlapping refresh once the run has re-proved (bd-ib-6sb5cn) ([590a51b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/590a51b43da155742ffbaa37a8fed627f6520b52))

## [0.241.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.241.3...v0.241.4) (2026-10-25)


### Bug Fixes

* **dispatcher:** read the failing stage's own output for a Petri needs-human cause ([fbc4305](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fbc43053067ff482bd0bf28832b00944f6ed5b54))

## [0.241.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.241.2...v0.241.3) (2026-10-25)


### Bug Fixes

* make governing scenario references deterministic ([2330cb4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2330cb43aa251b6f3f0c4ae9231786737eb9fdef))

## [0.241.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.241.1...v0.241.2) (2026-10-24)


### Bug Fixes

* make the DoD preflight take the spec-stated judgement the gate takes ([a06be8d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a06be8d68bcce41c8f11433a77a383cf67767ce9))

## [0.241.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.241.0...v0.241.1) (2026-10-24)


### Bug Fixes

* make the sandbox Python dependency sync a declared prepare premise ([521b1dc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/521b1dcfb21a8393bab34226c9bf42d22945f179))

## [0.241.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.240.0...v0.241.0) (2026-10-24)


### Features

* **dod:** share one governing-heading verdict across the citation checks ([1658bee](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1658bee77fb11823ee5c613026efd57edf99f0ba))


### Bug Fixes

* **dod:** reuse the earliest verdict matching the current digests ([7454027](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/745402709c6a664719eb9654b617c48ad2a1a4c8))
* **dod:** take the governing verdict at the filing display itself ([cd7ed7c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cd7ed7c16b557daf55e703290f65ec27423b886f))

## [0.240.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.239.3...v0.240.0) (2026-10-23)


### Features

* a registry-backed factory takes its client settings from the registry ([4e67085](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4e6708552aed21f878a8656912fd48c97a4ade0c))
* a repository naming the fleet default resolves it from the factory registry ([0f6c2b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0f6c2b4261e2488ad15e3c76d823ef1537909129))


### Bug Fixes

* a client-setting refusal names the source that supplied the value ([e3c9ab6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e3c9ab6c39fa696bcc502f5f018555e177f63f53))

## [0.239.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.239.2...v0.239.3) (2026-10-23)


### Bug Fixes

* **dispatcher:** key the sandbox env table on the factory's catalog environment ([24255db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/24255db67029ca15474c80b5b9a262741785d738))

## [0.239.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.239.1...v0.239.2) (2026-10-23)


### Bug Fixes

* a fresh dispatch must not read the item's recorded factory as a pin ([952bbbb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/952bbbb93561c65cfffc3a7f752adc206d39648e))
* a resume-routed dispatch is submitted to the item's recorded factory ([b24819f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b24819f0cfd4d129856899d23220b64a1a928e16))
* the currency gate grades the factory a fresh dispatch would reach ([b726d38](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b726d38a1085a43bc9d76be4b5b337739bf796cb))

## [0.239.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.239.0...v0.239.1) (2026-10-23)


### Bug Fixes

* **dispatcher:** scrub the target wrapper's Fabro credential from the currency probe ([8520a26](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8520a26a53ab7fccc6903f5e0e8aee00881dbd3a))

## [0.239.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.238.0...v0.239.0) (2026-10-23)


### Features

* cost every provider-limit-released run on its own factory, once ([8f6a231](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f6a231c89f82cb18f7f82d8822949af3ac34508))
* darken a sequence total on any unobservable attempt, and label it ([7ce9293](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7ce9293a0a6eda5670ec9a568e0923b171dba5f0))
* journal one attempt-cost record per attempt, stably identified ([7dd3715](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7dd371525f674eb360a3e7e2a588823ddeb4bb2d))
* sum an item's sequence cost from its records and the final run ([ab58a4f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab58a4f37057970f75dcbe28557c6f6622507d89))
* yield one attempt-cost record per confirmation turn, charged once ([86016b7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86016b766ee21327dbafb7a5bd71fc6210555463))

## [0.238.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.237.0...v0.238.0) (2026-10-23)


### Features

* **dispatcher:** verify the serving App reaches an adopter target before launch ([abb964e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/abb964e265560e45cb3013cedaeb7ec6e3765c89))

## [0.237.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.236.1...v0.237.0) (2026-10-23)


### Features

* **acp:** grade one confirmation turn's ending, so only a completed turn confirms ([88ce136](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/88ce1364096773a3444561eb40a63ac969e84aca))
* **acp:** journal every confirmation turn, whatever it ended as ([f523abc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f523abc1bda66c0a4dc8ddd630d0714830e31dd5))
* **acp:** mint one refused confirmation turn's hold from the probe's own instant ([8313e86](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8313e860b7b66d140b391ff24bd5e8693a1b8bc3))
* **acp:** run the availability confirmation turn as a bounded minimal factory run ([fb5f317](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fb5f317f5b7d466b7f5495a6eb4cb01a198da9d9))
* **acp:** schedule the reprobe cadence and name the ending each turn reached ([c52aa83](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c52aa83e59e445cc57f0ab0e4961d619a9cbd86c))
* **acp:** terminate a probe past its bound, skip its candidate, select the fallback ([e79f727](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e79f727dd3f0a3af3d1d5e9221a201127b9938df))


### Bug Fixes

* **acp:** place the confirmation turn in the factory declared environment ([73f74a3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/73f74a3708685a1bfa3ab3b9181efb0164cb0e85))

## [0.236.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.236.0...v0.236.1) (2026-10-23)


### Bug Fixes

* **drift-lane:** record the inert state once, not once per reconcile tick ([0853afe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0853afe42474c6f44dfed89af905901e0a8ed765))
* **reconcile-runs:** report the drift lane in the pass's own output ([e2e2edb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2e2edb82b60b71c49e4c5daf72bda7f54381280))

## [0.236.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.235.2...v0.236.0) (2026-10-23)


### Features

* declare the read-only engine verbs a snapshot composition may spend ([edb88c3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/edb88c312cc57cd8aa5f41c5af784f2c5b628997))
* hold the availability wait's evaluation time fixed across two compositions ([06cbf53](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/06cbf53f8d5cf7563e203fb4afa233dccc0eb9c0))
* name the governing condition and reevaluation instant on the availability wait row ([b4f8c6a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4f8c6a38d3e3de02385895cd6ea62bd889438fc))
* offer the exact clearance valve the availability wait's own condition sanctions ([642b609](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/642b609b3e68f4c8804913b13da5b22fec2b4f1f))
* read factory availability evidence through the production run reader ([5cd7d87](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5cd7d87e10b519f597bc3ea24573587feacd4f15))


### Bug Fixes

* omit the placeholder reason from the advertised clearance handoff ([11fcdae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/11fcdae89aa58583f032bd5f3ab7be39688e6453))

## [0.235.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.235.1...v0.235.2) (2026-10-23)


### Bug Fixes

* **headroom:** journal the weekly figures beside the five-hour ones ([d81134e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d81134e85b9fcb5e773d1c4f061cd68fae480478))
* **headroom:** skip a covered candidate whose weekly allowance is refused ([9aa078a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9aa078a11df6958a4a2bd826fb99c4798ad61a80))
* **headroom:** take the seven-day allowance from the five-hour response ([108bbda](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/108bbdaef83f98bbe032f35323e08f81bdb679ee))
* **headroom:** the weekly skip reads the status alone, and a floor of 0 disables it ([2777275](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/277727521266d41aaeaa3d95a5fad2d8bd6c7bf3))

## [0.235.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.235.0...v0.235.1) (2026-10-22)


### Bug Fixes

* **dispatcher:** refuse incomplete Definition-of-Done workflows ([47c030d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/47c030d3e44f1c0543685f3ca4c7a22b3fb8fd53))
* **dispatcher:** refuse unreadable Definition-of-Done workflow inputs ([6325cae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6325cae2c004c114887b1c21a21da01401388508))

## [0.235.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.234.3...v0.235.0) (2026-10-22)


### Features

* confirm expired holds from factory successes ([52f9fb7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/52f9fb7a98089031869a3dfecf66981ec057d32f))
* define availability probe timeout ([c00717a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c00717aae9198d350e752a4e65ee0644b374803c))
* name the outstanding confirmation as the governing condition ([3595f02](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3595f02e96c9d765798533ed5a44bf5b45c664f8))
* reject invalid availability probe timeouts ([dd40275](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dd40275155d9f0c209fcc83f2fcf2bade93ada30))
* require confirmation after hold expiry ([4d6524d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4d6524d07e0037d71bb246573f768bbc0bdda538))
* scope expiry confirmations to observations ([a53427c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a53427cb007a7bc49b3976c24a55927d6e13f743))


### Bug Fixes

* clear a post-expiry confirmation on a peer operator clearance ([077ce7e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/077ce7e823a862f1fdc11bdbd92f337557d3de51))

## [0.234.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.234.2...v0.234.3) (2026-10-22)


### Bug Fixes

* read a spec-stated citation of an existing subsection as its clause ([71baf4a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/71baf4acb1735073be15c7a78748e944233ba31c))

## [0.234.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.234.1...v0.234.2) (2026-10-22)


### Bug Fixes

* **drift:** bound the spec-stated judgement prompt to the judging model's input ceiling ([188ca5d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/188ca5d710e8ce9b8758ad169be30b4fd6a6b48f))
* **drift:** keep every H2 heading citable through the condensed spec tree ([078983b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/078983bb3c86aa8b15da57be29f6fa0e2eb72d80))

## [0.234.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.234.0...v0.234.1) (2026-10-22)


### Bug Fixes

* **dod:** carry the item's description, notes and lessons in the judgement subject (bd-ib-kt4mgw) ([97dcc3c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/97dcc3cc31acaba3cca91b9b7c111c470a78e52b))

## [0.234.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.233.1...v0.234.0) (2026-10-22)


### Features

* **drift:** advance the coverage frontier only behind a filed prefix ([f5cd1b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f5cd1b1d99ec91d049fc2868cb5ac88ebc6fd947))
* **drift:** file one drift-origin proposal per unstated behaviour ([3b09826](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b09826576ebe31ab0e97e5e859a5dc341fa924e))
* **drift:** hold a finding past the drift proposal queue cap ([9424bef](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9424bef608448d4f3fbd2a9632f409037cf3cd79))
* **drift:** judge every merge after the frontier in merge order ([e9a7e2f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e9a7e2f1ed838b6f36dd791d84b91eb5dd20c42f))
* **drift:** run the drift pass from every reconcile pass and never accept ([357919f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/357919fd7537dc4d82135f3a46b3bf6e81354ddd))


### Bug Fixes

* **drift:** file a held finding once a queue slot frees ([1875e8e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1875e8e5e39f68e21533327d32e8409da37c61e8))

## [0.233.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.233.0...v0.233.1) (2026-10-22)


### Bug Fixes

* read the plan item_status obligation through the status adapter ([1667392](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1667392f5cad0ea6b3cfe86afac3118542db9900))

## [0.233.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.232.1...v0.233.0) (2026-10-22)


### Features

* **orchestrator:** --since-version scopes the ledger-intent scan to one cut ([fceb559](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fceb5594a59a6160e6da34236c6a7ad9045a0fa9))
* **orchestrator:** ledger-intent scan emits nothing for stated intent ([d710195](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d710195830ef4b034225df1998c7ddd7c8dd86c2))
* **orchestrator:** ledger-intent scan lists the population with each verdict ([079a2ea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/079a2ea6ab1c1f2a8b5c327ea2ad05a6ce7c14ef))
* **orchestrator:** the ledger-intent scan records its own coverage attempt ([ab94ea3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab94ea3af938248f23753d63e04a530389671706))


### Bug Fixes

* **orchestrator:** a judge that fails to answer still records the scan attempt ([943be6a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/943be6a4664d90346c3fdda2ed3a1ed356aff3a3))

## [0.232.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.232.0...v0.232.1) (2026-10-22)


### Bug Fixes

* **dod:** compose the preflight's prompt through the package ([f5ebe18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f5ebe189a00d2c7f3a1f8c69dc3509b7df0c75da))
* **dod:** grade the item's riders and omit the judgement receipts ([366016d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/366016dbb44f2cc5fbcec55d20d4008beb39329d))
* **dod:** hand the judge the rubric, the ending contract, and nothing else ([ca9d711](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca9d711da3a4e097049b7d0c139264dd09039424))
* **dod:** name both digests on every judgement record ([c6eb142](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6eb14229c99e6a926cf15cf04b4ad627a0d299e))
* **dod:** omit the judgement receipts from the rendered goal ([5f5b438](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f5b43844c924adca683defca81171770ca500b4))
* **dod:** project one assertion per Definition of Done bullet ([a58333d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a58333d3f3b07ada1b3c66a13b58b9cfa1e80451))
* **dod:** refuse a Definition of Done section carrying a stray line ([c11f708](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c11f7087d4c104a19ef7bade03a09b867a93395f))

## [0.232.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.231.4...v0.232.0) (2026-10-22)


### Features

* **dispatcher:** correlate ACP selections to dispatches ([287cfd6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/287cfd625bf40269294ec65990b1cb4801b4be61))
* **dispatcher:** derive fallback warnings from selection records ([9274d74](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9274d74af735537f31804ad5d972ef3dbad95ea6))
* **dispatcher:** reconcile selected fallback outcomes ([879d21d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/879d21dbd110385aa797be3dd1db5216f47e019c))


### Bug Fixes

* **dispatcher:** bound the selection replay set ([d268447](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d26844711806abd760602bf7927c0a05142fa139))

## [0.231.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.231.3...v0.231.4) (2026-10-22)


### Bug Fixes

* **plan:** refuse a supersession naming a derivation that wrote another result ([d9ad714](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d9ad7144a069339ca42e15e6a5de6fc307c8ee75))
* **plan:** refuse a supersession whose obligation a later transition changed ([5349a65](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5349a658b241343159c69dc3da78a2ab3da6f3fc))
* **plan:** supersede a retained misderived obligation at a higher epoch ([6f16fc6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6f16fc653cd55b07edba5c51e6882f6457cab568))

## [0.231.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.231.2...v0.231.3) (2026-10-22)


### Bug Fixes

* **dispatcher:** grade the generator key of a declared record file ([24b681e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/24b681e2550e7083f48672c0343a069cde2b67a4))
* **dispatcher:** read the record-file declaration where a repository carries it ([46fae2c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/46fae2c89b73d04e7a5fe36839cff272e634d582))
* **dispatcher:** resolve a conflicted generated record file by its generator ([24a1b4d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/24a1b4d746cc1b84ae2813d46deee8e3f188b783))
* **workflow:** report a refresh only when the regenerating rebase landed ([5ef0d16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5ef0d16f9b104c13a924c26e72f6b2b8d003aa76))

## [0.231.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.231.1...v0.231.2) (2026-10-22)


### Bug Fixes

* **plan:** accept a misderived supersession of a falsely derived plan-level step ([d734c6e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d734c6e9cae9c42cccdb311d324f0e5d98aa6264))
* **plan:** never wait on a plan-level proof carrier entry as a work item ([dbfc650](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dbfc6506f6998254f69ef814215461490ce88dee))
* **plan:** rest a plan on a human pointer when no open carrier can be placed ([17817e6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/17817e60ef40ae26f7af9625c10dc4628a394277))
* **plan:** wait on an open plan carrier instead of deriving the proof leg ([5baa41e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5baa41e4fda8fb2be5708256e17bc6cee0426fc7))

## [0.231.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.231.0...v0.231.1) (2026-10-22)


### Bug Fixes

* bind DoD judge to selected credential ([690c10a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/690c10afd4a74484110cb13d767c4d12a9518540))
* report DoD credential fallback ([d34c510](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d34c51077a6ebabe202203e866702d54084feb08))

## [0.231.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.230.4...v0.231.0) (2026-10-22)


### Features

* add the read-only sandbox-images subcommand over the enumerated repositories ([5c7d832](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c7d832f1d0900944314ce54eafd71a2443207cb))
* discover the host-wide executing plugin builds for the image enumeration ([96708a2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/96708a24596b2aaa73efd0b14bdcf6baf0e90351))
* report an unreadable sandbox image source without truncating the rest ([2f7723c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2f7723c9b9efb3ae52c17d28a123a9c93f9f916a))
* resolve one repository's sandbox image sources through dispatch seams ([682d2a0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/682d2a0514e9972f8e01bc5395740875d654fe9b))


### Bug Fixes

* report a committed run config with no build executing ([6873acf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6873acf485e0311c2e91fe40684d531c12ae74c7))

## [0.230.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.230.3...v0.230.4) (2026-10-22)


### Bug Fixes

* **credential:** bound the freshness requirement by the credential-use window ([0ff3507](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0ff3507b0948a81f191b2a72381161ee50cf8dbd))
* **credential:** name the governing figure on both credential surfaces ([79813bf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79813bffec6dcbcca9e9521e6c1f4ed8fd3594b1))
* **credential:** reject an invalid credential queue allowance at admission ([b485e6e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b485e6e0f2f1ebe806509f32c14c7fb242c96fb4))
* **review:** re-land the proof-record recapture route ([98ffb4e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98ffb4ec4bda9182cb5e005bc8dc83572e5880e1))

## [0.230.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.230.2...v0.230.3) (2026-10-22)


### Bug Fixes

* **dispatcher:** compose only the model-fallback warning fact ([7a05e71](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7a05e71df173eb4277bd563358fe8a792b36f5b1))
* **dispatcher:** let an unattended drain pick past retired projection facts ([31faf4b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/31faf4b7c502a9d3298e00ae43823735760a836f))
* **dispatcher:** retire the projection-failure fact itself ([2aad5db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2aad5dbbd80f7d8d2b811d4fa47abbd7170193fa))
* **dispatcher:** retire the projection-failure stop-picking posture module ([d261010](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d2610109add2cdbb24094efb45ede4ec217a6096))
* **dispatcher:** source fallback history from selection records alone ([664e581](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/664e5811b694e5e394eacbfbb594dc179f2fc76f))
* **dispatcher:** stop claiming the replay obligation is discharged at the deletion site ([1fe9da5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1fe9da5afea3a04adb2055826a61e3e5f0fb42af))

## [0.230.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.230.1...v0.230.2) (2026-10-21)


### Bug Fixes

* **dispatcher:** re-enter the plugin-cache gate inside every agent session ([26c205a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/26c205a10a495b91573d2d8997da0105ab906740))

## [0.230.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.230.0...v0.230.1) (2026-10-21)


### Bug Fixes

* **plan:** a plan event echoing a marker is not the record ([87af07c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/87af07cf45d8e46c44eabe4d95baf8e027547351))

## [0.230.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.10...v0.230.0) (2026-10-21)


### Features

* gate the ACP clearance factory-native write behind every valve refusal ([09abef6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09abef60be4a74f27d8b6ca43a2440cf2104af96))
* let a recorded clearance lift the wait the previous evaluation scheduled ([3f97d78](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f97d78590c8c404c9509dcd865d0f8081ecf616))
* read an operator clearance back off the factory record that carries it ([51cd344](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/51cd344f764f0f9e466b3ecadda6f29fe8bdd143))
* report the observations an operator clearance retired on the factory ([358bfd2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/358bfd26b51a737996d2b23810e09d67de8d2f91))

## [0.229.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.9...v0.229.10) (2026-10-21)


### Bug Fixes

* confirm merged pull requests without check rollups ([3c5aa08](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3c5aa08e87db53befc7a15ba3ea0ef985c780ca3))
* distinguish unreadable pull-request views ([d5e05b7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d5e05b76350cc4b9e19d3c7efbb841cef45248bc))
* preserve merge-poll status checks ([f3deec7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f3deec7986c13598ec84b6638cef24560cbd20f7))

## [0.229.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.8...v0.229.9) (2026-10-21)


### Bug Fixes

* **dispatcher:** re-enter the plugin-cache gate before every declared check suite ([18d1534](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/18d153481e497d340a0f3dc807903ac04360fe75))

## [0.229.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.7...v0.229.8) (2026-10-21)


### Bug Fixes

* make full-history sandbox preparation safe for complete clones ([6a9c654](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6a9c65426e59ff0d15ad4b96fb8bd0455682d76f))

## [0.229.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.6...v0.229.7) (2026-10-21)


### Bug Fixes

* **dod-gate:** name the nested heading a check-4 finding is about ([15ab516](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/15ab5167fc197917cd37cbf00f94ab21f2f2302c))
* **dod-gate:** read a referenced heading as its whole nested section ([aceb4d3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aceb4d30adb606b26f3fe68c7a3084ca52fe77a7))

## [0.229.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.5...v0.229.6) (2026-10-21)


### Bug Fixes

* **proof-grade:** refuse a pull request whose capture parses as no record ([98aed49](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98aed499782a9397a5489131fa198592030fece0))
* **publication-head:** name the comment whose header carries no run id ([69e50f0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/69e50f05e6b684fe5d50032d9daf6298253563ec))

## [0.229.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.4...v0.229.5) (2026-10-21)


### Bug Fixes

* **reconcile-merged:** name the branch state and the search in the refusal ([ade83a8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ade83a8c4cf288ab9a9a7266bf1073db05c37f3e))
* **reconcile-merged:** search by item id when the branch pull request is unmerged ([d3b3bae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d3b3bae6fecbaec784ead3683e3457b46c1fb84e))

## [0.229.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.3...v0.229.4) (2026-10-21)


### Bug Fixes

* **proof-capture:** scope the program-text duty by what the replayer has ([4afda6c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4afda6c4bf840ba5ce75513e396d98e11dd9a2c8))
* **review:** judge a captured record's currency by comparing trees ([102b029](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/102b0299a8c041c8f98010273c55cbdc825aeeab))

## [0.229.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.2...v0.229.3) (2026-10-20)


### Bug Fixes

* **release:** release the [#3413](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/issues/3413) revert as v0.229.3 ([3ae2989](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ae29893ba2fb3984d098afa456659542e5204ed))

## [0.229.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.1...v0.229.2) (2026-10-20)


### Bug Fixes

* **review:** route a proof-record review verdict to re-capture, not review_fix ([151ae28](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/151ae28510434a54cd8b9663663a7d2955a8dc10))

## [0.229.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.229.0...v0.229.1) (2026-10-20)


### Bug Fixes

* **plan:** derive plan steps against the plan's own repository ([661fddb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/661fddbf6f95eac3ffcb39f04c13ad434511a745))
* **plan:** read a plan-own obligation from the plan's tenant at the chain read ([5bbba0c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5bbba0c582ec371153b961956777a7ad736c65f9))
* **plan:** read a plan-own obligation from the plan's tenant at the sanctioned write ([3525d3d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3525d3d0da4110c5ae994dc9a4973525190763bf))
* **plan:** read a plan's own obligation from the plan's own tenant ([39a721e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/39a721e06639c5d58b7fed8b5ef452323d170b6e))

## [0.229.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.228.1...v0.229.0) (2026-10-20)


### Features

* converge competing recovery consumers on one generation-fenced owner ([9e12ee9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9e12ee9a7f1198fcac4dd96670982f1c03b45303))
* defer recovery mutation behind a real safety barrier without losing the obligation ([e559a9a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e559a9afced457570882b24bd385f98527f39dec))
* reconcile a stale recovery pointer against current authoritative evidence ([f575ab8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f575ab8e004fa6dcaeac17f88ea5be14f5f2b58b))
* record each recovery consumer transition as its own observation ([f16b133](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f16b13331b37d0d6666fd6a8fbbab85623d41381))


### Bug Fixes

* **recovery:** record the consumer claim as its own durable transition ([078a69b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/078a69b09f335820af4e887b5b8e54b7caf8cf2a))

## [0.228.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.228.0...v0.228.1) (2026-10-20)


### Bug Fixes

* **plan:** recover a same-operation retry at an exhausted handoff budget ([736c48b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/736c48b1d5973ef5c1d58eba6c5d69723a867e2c))

## [0.228.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.227.1...v0.228.0) (2026-10-20)


### Features

* answer a retried relay operation from its own recorded observation ([bbde025](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bbde025d45d2d958ddd80f38c002f015a479a9fd))
* keep a relay's original deadline and sender across every recheck ([5c3da51](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c3da513c155519a11cb924670aae8fab4fdaf53))
* record a plan relay only after observing its target effect ([3b90e03](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b90e03b694f12dff7fcf8525db95d695e76ab42))


### Bug Fixes

* **dispatcher:** classify a lost-store ending by the recovered failure cycle ([129b66d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/129b66d661de1e765592e9d72ff0920f7e923213))
* **dispatcher:** journal the worker-exit conclusion beside the recovered failure ([fb9eb22](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fb9eb22ca10c2b892b35cca73c32cafd1b4d5f70))
* **dispatcher:** surface the engine failure a lost-store run logged ([b798e34](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b798e345575e1be043d225a2063b02bc618e98e7))
* export RelaySupersession from the plan facade its prose names ([eb0ab5d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eb0ab5d36f2af26d2ad7373f5957f08eed62ee1c))
* keep a rechecked relay's sender the party that still owes it ([9f2e3ff](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9f2e3ff2db7df8a7e2865ecf50fdbb3dfa478114))

## [0.227.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.227.0...v0.227.1) (2026-10-20)


### Bug Fixes

* prescribe parser-safe dod references ([4358bd2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4358bd22208fad6fd301b8b1677b103abafdceab))

## [0.227.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.226.1...v0.227.0) (2026-10-20)


### Features

* **capture-impl-gaps:** compose the gap-tied record for an uncovered heading ([4ac13b3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4ac13b30a7f5eae9b89943c56b5c5602ae072b22))
* **detect-impl-gaps:** a heading an existing test exercises is not a gap ([563e632](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/563e632e41ef8cfc91d869c3ebc76aa082d725f9))
* **detect-impl-gaps:** emit one gap per uncovered spec H2 heading ([60aa046](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/60aa046da55de5266892beaf4ecec54cda79c480))
* **detect-impl-gaps:** scope the enumeration with --since-version ([d2a9b5e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d2a9b5ee6c565751e6ca3467fa909a6a0ec02d48))
* **detect-impl-gaps:** surface a defective coverage entry as a finding ([91a38e1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/91a38e170c5776e8a81e6ee5b4a336061e7443cd))
* **detect-impl-gaps:** surface an entry that identifies no live heading ([14cd534](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/14cd534444f8cb19202e55d664934cbe24493868))

## [0.226.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.226.0...v0.226.1) (2026-10-20)


### Bug Fixes

* require canonical plan repository identity ([0f366ab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0f366ab069109987b769a080b9f20c37130fcc20))
* resolve legacy self repository identities ([c923cd0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c923cd05cad3db041881e8e7c6daaee50ab63297))

## [0.226.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.225.4...v0.226.0) (2026-10-20)


### Features

* define Definition-of-Done judgement core ([e4aa9bd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e4aa9bde911ed2c710851d04abd9a555db76432b))
* hold an item the Definition-of-Done judgement would rest out of ready ([29cc850](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/29cc85026c51c148fa57293912940ed0cd07dc57))
* judge the Definition of Done again in the pre-dispatch wall before claim ([5275620](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5275620d90adc2dc5d4bcf5057ce0733c086d689))
* record each Definition-of-Done verdict on the item so it can be reused ([22e1574](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/22e157457ad49c050992a82987b796db33603c66))
* reuse a recorded Definition-of-Done verdict while the item is unchanged ([2f20412](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2f20412876f0266977e1cd22671e4eff8d92140b))
* take the Definition-of-Done judgement on the host through the node prompt ([b103a14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b103a141769e2648e4c8af02baed77a37409de6b))


### Bug Fixes

* keep a command the kernel refuses to launch as routable data ([88d5641](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/88d56413a9f76d4b4c855af65d248de23ac51178))
* scope the Definition-of-Done judgement to implement-kind dispatches ([b27d267](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b27d267e222958de2ab2e89bf47537fb18311940))

## [0.225.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.225.3...v0.225.4) (2026-10-20)


### Bug Fixes

* **plan:** distinguish a chain with no obligation from a missing chain ([e4ea6ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e4ea6ac1bfdf243713effd3fbfb5d74e1a289f8f))

## [0.225.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.225.2...v0.225.3) (2026-10-20)


### Bug Fixes

* exclude plugin cache leases from payload provisioning grading ([2a22dbd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2a22dbde1aa579af6a62693b0c149b6db0f25fe0))

## [0.225.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.225.1...v0.225.2) (2026-10-20)


### Bug Fixes

* refuse explicit undeclared factory selections ([bbeb504](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bbeb504d934f87051b8c2d6d0ffe458b58da9a48))

## [0.225.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.225.0...v0.225.1) (2026-10-20)


### Bug Fixes

* **factory:** fail the implement stage on a partial-progress turn ([6a55ff0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6a55ff0e905b150447db2c4744aef2ce57dba881))

## [0.225.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.224.1...v0.225.0) (2026-10-19)


### Features

* **advisory:** score a scenario's own body, not only its heading ([a61fa69](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a61fa69c8a0d89d14bc00b9bf72923cbf97b9175))

## [0.224.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.224.0...v0.224.1) (2026-10-19)


### Bug Fixes

* **dispatcher:** route an explicit --factory into the admission claim stamp ([919c896](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/919c896f64973e31845630e6f5f44c1d563603cd))
* **dispatcher:** stamp the admission claim with the routed factory ([159ee03](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/159ee0371086c77c1a27549485044d42eed60de1))

## [0.224.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.223.2...v0.224.0) (2026-10-19)


### Features

* **dispatcher:** overflow an unpinned dispatch to the least-utilized free-slot factory ([35cc323](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35cc3234e20b61556c4c34f3727cf89b28a08559))
* **dispatcher:** read a factory's own scheduler ceiling through the facade ([d23fe3a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d23fe3a6e397fc8d369663e89125d51528db33b3))
* **dispatcher:** refuse a malformed dispatcher.overflow_factories before any claim ([e277ff1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e277ff1c56ee1568aeb587848f471773c5c9f7b6))


### Bug Fixes

* **dispatcher:** pin the unpinned path on env and rank once per invocation ([2ded8fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2ded8fb6af1eadeebf82e8913bae4ac6b961361f))

## [0.223.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.223.1...v0.223.2) (2026-10-19)


### Bug Fixes

* **proof:** create capture scratch directory ([d8beb3a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d8beb3a62f2b24a7c828901625c3ff74a26188e4))

## [0.223.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.223.0...v0.223.1) (2026-10-19)


### Bug Fixes

* name exhausted transient CI listings ([dd5d0d3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dd5d0d39699c91c788459e426a61783b6cda80d5))
* repoll transient master CI listings ([c6eb9c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6eb9c05418dedcf46514d0a2e50ca136830b78f))

## [0.223.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.222.0...v0.223.0) (2026-10-19)


### Features

* classify a registry-backed factory as remote for run-turn telemetry ([af3ce3a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/af3ce3af8030931a8e4721e77255f7612984ec26))
* report an unresolvable registry-backed factory as unobservable ([6f8f4b7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6f8f4b75a9ebd978798911a0393da90073ac300d))

## [0.222.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.221.0...v0.222.0) (2026-10-19)


### Features

* **dispatcher:** apply the wall budget in the watch loop, unmeasured means no cancel ([7708d46](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7708d465a297f389480ff8ed8bd2cb4409b7deec))
* **dispatcher:** decline a budget cancel as a non-convergence observation ([2db39c6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2db39c611c36321884a82aef0ac93e3965b0354b))
* **dispatcher:** export and read back a run's pointer before a budget cancel ([00aff2a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/00aff2a97b0f22739c3f367bb303b1b20e1be4f3))
* **dispatcher:** journal one run-wall-budget-exceeded record per budget cancel ([71f3fe4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/71f3fe466364d587d1a2d4a7e4614fe814bc7da9))
* **dispatcher:** journal run-wall-budget-held when an export cannot be read back ([4667952](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4667952aadd000bd4a5d82aba067522abe16a0b8))
* **dispatcher:** name a budget-cancelled run's publication on both surfaces ([a1a868f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a1a868f6812eaa6e2341fcb13198cacef836c001))
* **dispatcher:** refuse a wall budget smaller than a resolved node timeout ([ac83086](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac830868fb1450ffb328e0a7fb14e1d761dd0c94))
* **dispatcher:** resolve the whole-run wall budget through its three layers ([ed034b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ed034b17ea9cc91b7caf110f2cdd290278380f4a))
* **dispatcher:** rest a budget-cancelled item at blocked with needs-human ([3c91a49](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3c91a4939083a7be7d544d9ac73e417b16bc2fef))
* **dispatcher:** start the wall-budget clock when the run first reports running ([2700e91](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2700e911ab9d62b2c79ef18a0d7540c5f11e30bd))


### Bug Fixes

* **dispatcher:** anchor a resume on a run-wall-budget-exceeded record ([1980413](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1980413e43b459a2b4d08d38cca00aab1621a7c5))

## [0.221.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.220.1...v0.221.0) (2026-10-19)


### Features

* **work-supply:** clock-fired drain supply, one timer instance per tenant ([fefc2a3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fefc2a30344dd4ab3f68066e086fda1d136d2d71))


### Bug Fixes

* **work-supply:** run each pass as the operator, not as the root firing ([ad45339](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad45339ebe39c9a37edecfa260d3d4c0ad43e056))

## [0.220.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.220.0...v0.220.1) (2026-10-19)


### Bug Fixes

* **golden-master:** open the seeded work-item with a Definition of Done ([f63495a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f63495a193491e04e22fd9a048d50bc84066d7fb))
* **golden-master:** route the skeleton's implement node through codex-acp ([0db5604](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0db56042ad98c9e3c752ce2ddf0fac9435e61d13))

## [0.220.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.219.6...v0.220.0) (2026-10-19)


### Features

* **dispatcher:** add the read-only idle-slot-audit subcommand over priority epics ([cdc72be](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cdc72be5ff6b59343d1aa939cf2d3c3d1996367c))
* **dispatcher:** classify a priority-epic child against the idle-slot class vocabulary ([4611e95](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4611e953deaa21daca247a9978a95da75feaaa25))
* **dispatcher:** hold a ready priority child on the shared admission verdict ([c93c7fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c93c7fae0505199b31ea05cf68c96e754340c5e8))
* **needs-attention:** surface an empty factory queue beside dispatchable priority work ([3031967](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3031967a0cb80e006df7abff4ad3acd601b4b973))


### Bug Fixes

* bound agent stages to their prompts ([b31f25d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b31f25dd4d64199c58b27298a4bdbdb2246763dd))
* **dispatcher:** a blocker with a live run blocks, and one without is a stale edge ([d705695](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d70569544c95cb63373322005205fe66949ee32d))
* **dispatcher:** a queued run or an unreadable board composes no idle-slot finding ([b7d3ed4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b7d3ed4ed961f50dfeadcba6d483c0789bfc0ac0))
* **golden-master:** record origin/master after seeding the throwaway repo ([a7ee81a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a7ee81a296bb68aa5e905db450a8c5c9ab4e68a3))
* **golden-master:** waive the master-CI preflight for the throwaway repo ([bc0f6a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bc0f6a59182254c41d8a1d87723c9c381cfe232c))
* **image:** keep the root container from writing bytecode into the mounted checkout ([e34c64e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e34c64e030872b240eed282a4e4819c1e3986f45))

## [0.219.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.219.5...v0.219.6) (2026-10-19)


### Bug Fixes

* **image:** drop the --mode flag the dispatcher retired in July ([b7a7510](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b7a7510d8a1240a63b3d2d13bf1e4faed10a6947))

## [0.219.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.219.4...v0.219.5) (2026-10-19)


### Bug Fixes

* **image:** bake the plugin root members the launcher's payload check requires ([b394d78](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b394d785f4456e755d0a72a920c46cddbf38b6be))

## [0.219.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.219.3...v0.219.4) (2026-10-19)


### Bug Fixes

* carry cancelled Fabro factory identity ([5c9eec4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c9eec4a4339ff1097ddade6bbe8b2b7825a4727))
* classify cancelled Fabro run terminal ([d3feaed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d3feaed6540fbbb0c8d8c02d90a86bf788dbf566))
* make external Fabro cancellation disposition fail-soft ([660ea56](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/660ea56f09f38d3525ced052ab7ecab55333f015))
* rest externally cancelled Fabro runs ([2e01e62](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e01e624dafd068b917993ab1e82510647b8ae4b))

## [0.219.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.219.2...v0.219.3) (2026-10-19)


### Bug Fixes

* **dispatcher:** read a Fabro start time that carries its own UTC offset (bd-ib-fjpgxu) ([1b38dcf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1b38dcf899ff229d745440573ddba97b66098f36))

## [0.219.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.219.1...v0.219.2) (2026-10-19)


### Bug Fixes

* **golden-master:** select the seeded work-item with --status all ([43cd785](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/43cd785943a4aaa736eaf5bea417889a433a533f))

## [0.219.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.219.0...v0.219.1) (2026-10-19)


### Bug Fixes

* **config:** route implement and fix back to Codex Terra; gpt-6-sol is refused on the ChatGPT account ([78d6784](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/78d678426348d30d76fd4e4d69b2d99234063d5a))
* **config:** run implement and fix on Claude Opus 5 with a Codex Terra fallback ([51087b2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/51087b22141809dc5d5b05174fd62176dbfbb333))

## [0.219.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.218.0...v0.219.0) (2026-10-19)


### Features

* **dispatcher:** refuse a registry-backed factory entry that also commits an address ([bd3e04e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd3e04ea945a8d59d2d354eb3ab07ca1f0774124))
* **dispatcher:** resolve a registry entry's container-daemon address, and refuse an unusable one ([e677977](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e677977c6dda121b448a7d7fb46e7cee92f7f083))
* **dispatcher:** resolve a registry-backed factory's address from the host registry ([953fbb3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/953fbb30f6d33c2fb2c0c24aa437bf599726ab5f))

## [0.218.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.217.1...v0.218.0) (2026-10-19)


### Features

* add factory run reader coverage ([9b431de](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9b431de8f4559d2d55fc8eea87f6a68d0808272a))
* cover admission factory reader wiring ([a940830](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a9408304080007d615bac25be069a778cbde1bfc))
* cover loop factory reader wiring ([491199f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/491199f0ec92a77d2d11a9f12600cb715020d3f5))

## [0.217.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.217.0...v0.217.1) (2026-10-19)


### Bug Fixes

* refuse ambiguous merged PR body matches ([73aeb11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/73aeb11e524031ec63f7a7ac5abf53511681ac5f))
* resolve merged PR body matches ([37b83d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/37b83d6a6af40627f8949da8aa864f32003e6a5a))
* tier merged PR body mentions below identity matches ([86c191e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86c191e360e4c76f748a6e8739d63deb16e29f12))

## [0.217.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.216.2...v0.217.0) (2026-10-19)


### Features

* **dispatcher:** carry the cluster gate's state word on the janitor-post-merge row ([5ab300a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5ab300a0218c7a11c1f13ba3294294efb49bc196))
* **dispatcher:** carry the submitted tree hash on the cluster janitor row ([02d54b8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02d54b8e9fe381fe07028ce323aacb3ab7ecb279))
* **dispatcher:** copy the gate verdict line's Job identity onto the janitor row ([a8fadf2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8fadf21b0bf6b84d223ab1053c519b28edbb22c))
* **dispatcher:** name the resolved check-suite venue on the janitor-post-merge row ([788905a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/788905acad9be8ba7bae681c0ef67d2690b45fa1))
* **dispatcher:** name the rule that chose the suite on the janitor-post-merge row ([b126995](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b126995026fbed593ec6084a678999c8fe21d634))
* **dispatcher:** stamp the check suite's start on the janitor-post-merge row ([b29f2f1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b29f2f1e783644d8e36c256b3c39abf448477e19))


### Bug Fixes

* **dispatcher:** answer an absence for a submitted tree that cannot be read ([46e5d02](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/46e5d0282deeaa385111ce0ba4c1ef7030dc6e33))

## [0.216.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.216.1...v0.216.2) (2026-10-19)


### Bug Fixes

* **dispatcher:** never confirm a candidate unheld on evidence nobody could read ([05189f9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/05189f91ea4323880d07afc5aa2c9ced4c4cffcb))
* **dispatcher:** retire a hold by a later matching success read from the factory ([bca828d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bca828d29edc9a2aac7290a8aa0166f1a4d75f72))
* **dispatcher:** retry an unavailable availability source on a bounded cadence ([66a90b8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/66a90b8a32cfa3d9bb644c1d88f40426edec19a9))
* **dispatcher:** wait on an unavailable evidence source under its own condition ([ce6b8d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ce6b8d57efc69f4eecdf094422aea31f26001100))

## [0.216.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.216.0...v0.216.1) (2026-10-18)


### Bug Fixes

* **plan:** name the bare resolvable identity for a forge-path repo (bd-ib-eebjcl) ([067dce3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/067dce34e61021c6ad498f36694e67355657e9f7))
* **plan:** name the unresolvable repository in the refusal (bd-ib-eebjcl) ([011dc06](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/011dc068d7b77faf3ce48c5626240669da3c99ca))
* **plan:** refuse an unresolvable required_result repository (bd-ib-eebjcl) ([cd5b2e8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cd5b2e80f35be6034abf9c4dc9367224304efde3))
* **sandbox:** carry the changed directory and match a glob against the protected set ([9d1c5fd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9d1c5fd13ebb0f442aa50afdac55867d5dfb82d2))
* **sandbox:** drop here-document bodies and read a command line by line ([35fe2fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35fe2fa6ee10518b0795a425b53a7234ae16c9b4))
* **sandbox:** refuse an agent command that removes a run protected path ([8fb4ccd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8fb4ccdd6c59405529975fe8cf1deb01b46f53ea))
* **sandbox:** refuse the whole tool call before any segment of it runs ([c711922](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c71192212fa7314d2f088cae17193e373a1dfba1))
* **sandbox:** resolve a removal target to its canonical path before comparing ([11fb7e2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/11fb7e2d0cb1592a9a3853a94c5286acd8ae1068))
* **sandbox:** resolve each removal target so an agent-made link cannot stand in ([4e0d341](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4e0d341679644fe17a899f5a5fa88858cdde7163))
* **sandbox:** substitute a variable this command assigned a protected path ([81ed639](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/81ed63911b1f9df58d4e1f7d0035620d84ad7bfc))
* **sandbox:** the guard reads the no-target-directory spelling too ([67e27aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/67e27aa26c06e2441b9aececf4aa8eee145027cc))
* **sandbox:** the guard spares a destination that is already a directory ([120b0d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/120b0d509cff1f0c5f26817be64ca838afe0930f))
* **sandbox:** the refusal quotes the word that stands in for a protected path ([a1ca069](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a1ca069bc83522f515332d29ad03079cd38708c2))

## [0.216.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.215.2...v0.216.0) (2026-10-18)


### Features

* **dispatcher:** name the served scope and source on the preserved tree ([a1a0869](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a1a086931c561e6ab8ecac1f541ae9398ca594c0))


### Bug Fixes

* **dispatcher:** read a removal in the server's nested run-files shape ([835b1fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/835b1fa82dac1f60123fed28b72c58e2b62e3aaa))
* **dispatcher:** read the deployed factory server's run-files shape ([5e4af39](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5e4af39f566ffc1981d6d2309512c89e12563137))

## [0.215.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.215.1...v0.215.2) (2026-10-18)


### Bug Fixes

* **dispatcher:** stop a notify row's dispatcher run id counting as a factory run ([fa2e338](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fa2e338dfb6d0b8fd9fd8bad696653f19f862e4f))

## [0.215.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.215.0...v0.215.1) (2026-10-18)


### Bug Fixes

* **factory:** a Green-exempt non-.py head commit claims no open Red (bd-ib-rv7g4z) ([bb9364d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb9364d2b4eed17431d04fbb3bbb1969d171639a))
* **factory:** pr_refresh records its own cause for the needs_human terminal (bd-ib-rv7g4z) ([c6d80f4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6d80f492a179dd39396578414267fa2229b7871))
* **factory:** the needs_human terminal names the failing stage's own cause (bd-ib-rv7g4z) ([d09e651](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d09e6518ca59e6f5a6b3cd6c3b983ce849749427))
* **factory:** the open-Red reason requires a changed .py in the head commit (bd-ib-rv7g4z) ([09437af](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09437af484629fc127fd2b3dfbf1e92beb16517c))

## [0.215.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.214.1...v0.215.0) (2026-10-18)


### Features

* **dispatcher:** grade the verified Proof of Done record per assertion in the sandbox (bd-ib-kcq6pu) ([b591d95](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b591d95c18adb2ec0f19699d0185291a40196ac2))
* **workflow:** add the proof_grade command node between proof_verify and pr_refresh (bd-ib-kcq6pu) ([716ffb2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/716ffb26c78f372a49602734e4f1c45a710830e8))
* **workflow:** bound the grade retry at three recorded failures (bd-ib-kcq6pu) ([e504756](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e5047569c6650dd7c9d820120b73578fe758df84))
* **workflow:** route an ungradeable record back to proof_verify through proof_grade_route (bd-ib-kcq6pu) ([e2162d0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2162d0789c1bd30558c31d6c4ce402d8af48ffb))


### Bug Fixes

* **dispatcher:** count a grade failure from the count that stood, not from a truncated file (bd-ib-kcq6pu) ([d5ec86c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d5ec86c037936dc0cc520ec55be6a65dee6d8b36))

## [0.214.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.214.0...v0.214.1) (2026-10-18)


### Bug Fixes

* **dispatcher:** complete a stranded terminal run through the Dispatcher's own disposition (bd-ib-m0t0) ([3da0c56](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3da0c563bdd95e40baf9329e46459c7ce45520f0))
* **dispatcher:** emit what a reconcile-runs pass's claim lane did (bd-ib-m0t0) ([749af6d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/749af6d7bb379659ccfb9c8633b74a870be53721))
* **dispatcher:** fence one claim recovery and converge its replay (bd-ib-m0t0) ([e335801](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e3358013569c1af7666b67c084493ab36cad4110))
* **dispatcher:** release a stranded dispatch claim whose run the factory reports absent (bd-ib-m0t0) ([ff361df](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ff361df6b75d850a627b7e6272ea6404b1a2bdd0))
* **dispatcher:** rest a second consecutive absent run at blocked / needs-human (bd-ib-m0t0) ([c6a7253](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6a7253b94bf22cedff5456f58400aa285b5cf8e))
* **dispatcher:** stamp a pending dispatch claim at admission and the host on the run stamp (bd-ib-m0t0) ([25f644c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/25f644c55b58f82789085503be5a81705193750d))

## [0.214.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.213.2...v0.214.0) (2026-10-18)


### Features

* **dispatcher:** name a seeded placement in the goal brief as an interrupted prior attempt (bd-ib-kn7ktk) ([d117462](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d117462b8454f5563aab04a712ba66003d81f572))
* **dispatcher:** name the lost run and the asked sources on a fresh recovery route (bd-ib-kn7ktk) ([fa382fe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fa382fe02b80af6ee4217637f4fbdb863532dcbb))
* **dispatcher:** name the published-tree source a loss record asked (bd-ib-kn7ktk) ([da02b01](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da02b01011b5357a62df4f8f8fb7a59edecc1775))

## [0.213.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.213.1...v0.213.2) (2026-10-18)


### Bug Fixes

* **dispatch:** require the Codex credential only where the routing launches Codex ([10614eb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/10614eb4de48885d1fccacc3d65546d77193bc6d))

## [0.213.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.213.0...v0.213.1) (2026-10-18)


### Bug Fixes

* **hooks:** allow a guarded tool call while pyproject.toml is conflicted ([9aa2e36](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9aa2e36d3893e15a7fe355f966d4df26a868992d))
* **hooks:** route every uv-launched PreToolUse guard through the launcher ([accc235](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/accc235dfafbc6733e52e0388fb9ecb2f347f45f))
* **hooks:** say on stderr which guard a conflicted manifest stood down ([3b654ab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b654abedeea7e7dbc05b71c2430616d46bf73e4))
* read a Petri-era routing stage's failure cause for needs-human records ([9a42327](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a42327968b4790ff4d4f9c17f7df3f6462b49fc))
* read a Petri-era routing-stage failure through its measured event shape ([7b68a13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7b68a13db23f57ae8b114d83d461ffc07d6a93c7))
* **resume:** count only resumes that created a factory run toward the bound ([168ea53](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/168ea537e635026553e2a9c89a2cf3efaf89c975))
* state an absent needs-human cause rather than omitting the clause ([ab8e2c7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab8e2c72b155ee1484c883f4b68da96cf6ebb9ec))

## [0.213.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.212.0...v0.213.0) (2026-10-18)


### Features

* **dispatcher:** decide and record one terminated run's tree preservation ([580fc12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/580fc126e85ab40ff42a0e1906893c6ac19ef031))
* **dispatcher:** decide which checkpoint-failed runs need their tree preserved ([d3d2907](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d3d2907d97705af94df6111914b3107da1a12ac8))
* **dispatcher:** preserve a terminated run's work by pointer and by tree ([f2126dd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f2126ddb5c5b54bf72b9e7b6ae3f6550612ece0c))
* **dispatcher:** publish a checkpoint-failed run's tree through the forge Git Data API ([52bc727](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/52bc7272ede97efb7484b78e55bb76e24f956308))
* **dispatcher:** read a checkpoint-failed run's changed files from its factory ([4656840](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4656840ae70852f94b6505c19b5f4934bb2905c6))
* **dispatcher:** read the base commit a checkpoint-failed run's sandbox was staged at ([6b15e92](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6b15e921850e9edb579918f8070dd694a2f1928d))
* **dispatcher:** record a failed tree preservation and name the step that failed ([b6fed17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b6fed1795e0fdb0d3e5c764a2c4dd3ef4a11a8c1))
* **dispatcher:** record a successful tree preservation on the work-item ([a038b00](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a038b00f9248d9ab6881159a334e300412ad7d32))

## [0.212.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.211.6...v0.212.0) (2026-10-18)


### Features

* **gate:** branch the pre-push gate onto the delegated client ([e7c000f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7c000f220296faefe48f7f7cbc3119c128263a8))
* **gate:** opt in to the delegated pre-push gate ([6657a29](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6657a2935d494c485bf106dafa332227f4acb28c))

## [0.211.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.211.5...v0.211.6) (2026-10-18)


### Bug Fixes

* **dispatcher:** give the MiniJinja escaper its own cohesive module ([f90617a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f90617ad12f743bf903109b515962626e18f4e54))
* **dispatcher:** install the worktree-discipline pack in the sandbox prepare chain ([5273c56](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5273c561c101e79f1aeb67b5eaf4772b0dbc77d4))
* **dispatcher:** name the sandbox pack provisioning in the fleet defaults ([caf169f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/caf169f5d4e7fbafcb6eed07cbe16138476a19a0))

## [0.211.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.211.4...v0.211.5) (2026-10-18)


### Bug Fixes

* **dispatcher:** give the targeted dispatch's admit-and-launch step its own module ([0fbc33a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0fbc33a84db16314791106f3776327313ad961f8))
* **dispatcher:** hold a released item whose earlier run has not ended ([bd6f1b9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd6f1b973461a732209a7a49355db89e095cce15))
* **dispatcher:** hold a released item whose forge or factory cannot be asked ([902952e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/902952e0935fd256f3d7d93ed759b11abc973d8f))
* **dispatcher:** hold a released item whose ownership lock is held by a live process ([164fb53](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/164fb53f4c08cc2948124966f5bc9841c4360f69))
* **dispatcher:** hold a released item whose publish branch already merged ([d88f3fc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d88f3fcdbb694f08a6f1a78b1d884ab03011b8e7))
* **dispatcher:** journal a recovery route at the launch, not at the measurement ([fd6f8c4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fd6f8c4d2abc10d907adb9f4984ad3d9f18a4500))
* **dispatcher:** route a released item to a resume before admission ([8a8b602](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8a8b602e4026928af733faa90c23eedb19af207c))
* **dispatcher:** seed an unanchorable released item from its preserved commit ([8bb36fd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8bb36fd3d58802c659dde10f3e786c2c5b30e38c))

## [0.211.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.211.3...v0.211.4) (2026-10-18)


### Bug Fixes

* **dispatcher:** authenticate publication before mutation ([a4e8acc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a4e8acca07c5554298038bb07b7f5e9e1be7622b))
* **dispatcher:** authenticate terminal publication ([c934b61](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c934b6108fb19d9b163a25ce9d12f003d6317ebc))
* **dispatcher:** complete the route the engine actually ran ([468f47b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/468f47bf1b422d54040a7a804666308c86d11b7c))
* **dispatcher:** fail closed on an unmeasurable success route ([01b16b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/01b16b47b51287c661d60b5b13e94784f20e6e8b))
* **dispatcher:** fail closed on malformed node outcomes ([e303ace](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e303ace5632b861aac54c7b33d7d65dad4ae7c1a))
* **dispatcher:** fail closed on unavailable terminal evidence ([90fee96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/90fee96a0726cc8a2de6029ac1d60c483690e929))
* **dispatcher:** grade the route the engine actually graded ([c4808ca](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c4808cacdfb99f11f311026019e4abc871cadcc5))
* **dispatcher:** journal terminal evidence conflict ([612d9cd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/612d9cd85be008ad129dd9d2430c918298a94ec9))
* **dispatcher:** preserve non-green terminal controls ([2ae200b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2ae200b7dc26dd03a1d0fc66a8d8e1a6bce065ea))
* **dispatcher:** reauthenticate publication before mutation ([fac0a47](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fac0a4769f8dffa20a8bfdf958f6a6afefa84061))
* **dispatcher:** reconcile terminal success after store loss ([675c7a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/675c7a5b88e50a72b58fe475f4ac55aa120f4cb0))

## [0.211.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.211.2...v0.211.3) (2026-10-17)


### Bug Fixes

* **proof-capture:** anchor a git-history reproduction step to a fixed sha ([3578320](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3578320f708f0aac196b33027622076ac0917603))
* **proof-capture:** give the moving-HEAD reason inside the anchoring rule ([2529dcc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2529dccc827f9e06a32d81253b2297541d478807))
* **proof-capture:** work the anchoring rule with a rejected and an accepted example ([21d59e8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21d59e80262ffe94addc2e96c670f310385bace3))

## [0.211.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.211.1...v0.211.2) (2026-10-17)


### Bug Fixes

* a node-deadline guard outranks the legacy release arm (bd-ib-yw7otf) ([296c7a0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/296c7a0709332f866e10fe577f99f0044388cd00))
* classify an ACP turn timeout as a node deadline (bd-ib-yw7otf) ([1f752e4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1f752e4701ea08a8340a97d58c1c283ddf8c8af9))

## [0.211.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.211.0...v0.211.1) (2026-10-17)


### Bug Fixes

* assess session headroom where no fallback chain is declared (bd-ib-vim5gc) ([ccac312](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ccac312deb00255d7c816ec2b1796aa2700ebc5c))

## [0.211.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.210.0...v0.211.0) (2026-10-17)


### Features

* **dispatcher:** classify a terminal provider-limit failure for release ([3986e9c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3986e9cfc5f814d003c21063104a49d4e866cd7c))
* **dispatcher:** perform the provider-limit release and free the claim ([d64c306](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d64c30628363bc1916c402a265524691448eea47))
* **dispatcher:** record the hold and the release a provider limit observes ([4c70bac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4c70bac483198fa8214670ecafc9dcd59821d5b6))
* **dispatcher:** release a terminated provider-limit run instead of blocking ([e92612b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e92612b878cd0cef795ad7a84dc8f0c552ca8056))


### Bug Fixes

* **dispatcher:** settle a provider-limit replay against the item, not the row ([49ca042](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/49ca042b6235da29b8c34bba4c301ba1e4bb18a5))

## [0.210.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.209.0...v0.210.0) (2026-10-17)


### Features

* declare the cluster venue for this repository's janitor (bd-ib-26deyw) ([c047a7a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c047a7a548aa39e8cc991724d50fc6efb6da2a73))
* report the janitor red when the cluster gate reaches no verdict (bd-ib-26deyw) ([7064345](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/706434538170c56b10c08c46989aa3a9dfc5f4bf))
* run the janitor's cluster gate with the dispatch-route scrubbed (bd-ib-26deyw) ([ee572c3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ee572c3ad50306b7d4cce557e730ffa4ee536bdb))
* run the post-merge janitor's check suite as a cluster Job (bd-ib-26deyw) ([d23458a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d23458a7bcc78da4197773fdfdf6a15a9075850d))

## [0.209.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.208.1...v0.209.0) (2026-10-17)


### Features

* **canary:** define the canary work-item in a committed fixture template ([e08c040](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e08c040254f02aa693c88526fdaf56405f7d13fd))
* **canary:** file a fresh canary from the fixture and dispatch it by name ([c7f18b0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c7f18b053ac94b715fd2a9075f4d627701b5b737))
* **canary:** label every canary the recipe files as a fixture dispatch ([66fbc24](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/66fbc24199e3b3f39126d4d6a3584c188ff88131))


### Bug Fixes

* **canary:** grade the factory name before filing a canary ([68967f6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/68967f6946c65258754397b839c2eb1cd822d3cb))
* **canary:** refuse a canary intake routed anywhere but ready ([bd7c9bd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd7c9bdb6cc9e8d288f0fd9b8b44f299336206b7))

## [0.208.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.208.0...v0.208.1) (2026-10-17)


### Bug Fixes

* **janitor:** name each scrubbed variable on the janitor-post-merge journal row ([2cb9688](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2cb968892b89f4d66d8f668a086d0be30bab84e0))
* **janitor:** record an empty removal list when the dispatcher carried nothing ([8834937](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/883493780a0fa22dd7c46e6340f25533a894a584))
* **janitor:** scrub the dispatcher's factory route from the janitor check run ([2e23b06](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e23b06b994829889a461d154e60e67a788c5791))
* **janitor:** scrub the dispatcher's invoker attribution from the janitor check run ([6fa3b2a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6fa3b2a894c888b35deda99b9bc089255a6ac05f))

## [0.208.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.207.4...v0.208.0) (2026-10-17)


### Features

* admit a dispatch the factory cannot fall back for (bd-ib-wvj4rk) ([9bd8616](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9bd86161b41723ea8134ea2467c3bcb29612f17c))
* gate config_options on each node's selected candidate (bd-ib-wvj4rk) ([2c34e4d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c34e4d30e91fa6f23a1e35bd8ad2e358537f772))
* journal the per-node ACP candidate selection (bd-ib-wvj4rk) ([bb5e2c9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb5e2c93eb9d3010ae6e75b2bf58d2f349a8dac9))
* label each ACP node with its selected candidate (bd-ib-wvj4rk) ([b233502](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b233502ad46a29b9696e7558b83384dde77edc9d))
* render the selected candidate as a node's only adapter (bd-ib-wvj4rk) ([144c11e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/144c11ecc769fdeb9d8109e16eb6017fbef40ce4))
* select the first eligible ACP candidate per node (bd-ib-wvj4rk) ([18f1675](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/18f16758a105d04020bcc69bc08f0d5703be34a1))


### Bug Fixes

* decompose the overlay leg instead of packing call sites (bd-ib-wvj4rk) ([a17f96f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a17f96fcd80fae65344c4a4e55a42cf8bf2c1375))
* share one skip projection across the selection and headroom records (bd-ib-wvj4rk) ([a631e10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a631e10bdee78b81a616c6e57ae2c37dc4a10aa4))
* thread the admission verdict to the per-node ACP selection (bd-ib-wvj4rk) ([3b5a567](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b5a5673a0628f229a35ab91611a4233c8cc1828))

## [0.207.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.207.3...v0.207.4) (2026-10-17)


### Bug Fixes

* bound the re-probe wait by consecutive rounds it could not re-resolve ([16c07a1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/16c07a1353fa8bcb2c57e794131f9805f96d6901))
* **dispatcher:** empty every wrapper-injected name for the re-resolution child ([276d375](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/276d37551ef2ea637c121fd86e28fc8c83ac6fb7))
* **dispatcher:** project the credential the re-probe wait retired on ([0766415](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0766415e057cc7728cf853fc1f1d1b9f36847cbb))
* name the probed credential in every credential-reprobe-refused row ([2e24ba2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e24ba25d2c35a3b7d879d0823e70c19d682f5fe))
* re-resolve the worker credential through the configured wrapper per re-probe ([377e6d2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/377e6d2f29279362dc7adbe05de39b7528d20c62))
* retire the re-probe wait only by the probe's own next result ([942a46a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/942a46a12d9944ee4229ee31e47a87760cfb50dc))

## [0.207.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.207.2...v0.207.3) (2026-10-17)


### Bug Fixes

* read an unarmed pull request's null auto-merge request as unarmed in pr_refresh (bd-ib-fisgni) ([cd51ba6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cd51ba6edf058043f6deeca90e064afcbc515f40))

## [0.207.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.207.1...v0.207.2) (2026-10-17)


### Bug Fixes

* carry the bare-quote pr_refresh into the groom variant (bd-ib-be5r7o) ([b184b3e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b184b3e9c6bd17594353c40e8b5b675d4d5c05d7))
* hand jq a bare autoMergeRequest path in pr_refresh (bd-ib-be5r7o) ([8ac7048](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ac7048b420db3fa8a98017177b630b91edf5285))
* hand jq a bare mergeCommit.oid path in pr (bd-ib-be5r7o) ([4492b23](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4492b23716f6a4599290d38379bcf2845d1d0101))
* record the pr visit count as a bare number (bd-ib-be5r7o) ([8b5c2a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8b5c2a55b67874909af95a59ba276021c40ba7ed))
* refuse a backslash-escaped single quote in any node script (bd-ib-be5r7o) ([027348f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/027348f33b4b9bddfc3ddfafbea6a99f8ffb545d))
* write the non-converged reason with a bare printf format (bd-ib-be5r7o) ([b9d153c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b9d153c34c562a5eceb14900c5ff0d11884a9e1a))

## [0.207.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.207.0...v0.207.1) (2026-10-17)


### Bug Fixes

* **exhaustion:** clear every live record of the provider an operator names ([127f461](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/127f461d5eaf04ad968cecf540b87e330947affd))
* **exhaustion:** key record liveness on the account as well as the vendor ([d1cfd13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d1cfd13a09e958d3cb1f6b0accb85a7676477ccc))
* **exhaustion:** key the provider-exhaustion record on the credential account ([95c3ec2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/95c3ec2193a8d8390bd0fb2c367e62f96144da13))
* **exhaustion:** refuse a dispatch whose projected account cannot be read ([384a237](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/384a237044236d7d72bea234fa0d13a8a7804f3e))
* **exhaustion:** scope an account-named exhaustion record to that account ([028d6e0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/028d6e063043b6d2cdfed672112d33f14306c7c2))

## [0.207.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.206.0...v0.207.0) (2026-10-17)


### Features

* **dispatcher:** journal the provider's reset claim without letting it move a skip ([b53a604](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b53a6040d87a9ee1467cbb6aaf8de39d4777a152))
* **dispatcher:** name a projection skip apart from a floor skip on both records ([49e6e00](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/49e6e00048ba61ec622769dcc4422aa519fd4245))
* **dispatcher:** project the instant a reading's five-hour window empties ([2ad7f7f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2ad7f7ff2c3c452dfe9891ab4b1fc9c3a543ef17))
* **dispatcher:** read the committed admission horizon the projection skip is governed by ([61c132e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/61c132e25323b84153d096b6bdb437e46e3be505))
* **dispatcher:** skip a candidate projected to empty inside the admission horizon ([800de10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/800de104b01cf643f98548a94c43f87f0d81efab))

## [0.206.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.205.1...v0.206.0) (2026-10-17)


### Features

* **plan:** judge each plan record against its own release repository's remote ([8f6c8da](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f6c8da40a9afab4131a6210f8e987dbb51f503a))
* **plan:** name the release repository a plan record's build identity carries ([ab6d82c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab6d82cd74ac49316853fbceeb4cf688c0292164))
* **plan:** read release tags from the forge remote, fail-closed ([0ba2d0d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0ba2d0d7b56cec18f38bb256d9f162e1203ad8b5))
* **plan:** resolve each plan record's release repository through the forge ([1ee2e39](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ee2e394a29e4902ab962eb7d1c67ac35fdc527e))

## [0.205.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.205.0...v0.205.1) (2026-10-16)


### Bug Fixes

* **pre-push:** a push that only deletes refs skips the pre-push aggregate ([44cd126](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/44cd126a0f4d01481dcb5b35e33bb5fbfe7cdbd4))

## [0.205.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.204.0...v0.205.0) (2026-10-16)


### Features

* **dispatcher:** bound a derived hold from its attempt's occurrence time ([85a44d3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/85a44d30bd2e8aafb20ef7c028e6e8a72d6c2852))
* **dispatcher:** derive availability observations from factory-native run records ([9e1086e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9e1086e7f0c8771880691b213f6123652c1a186c))
* **dispatcher:** filter admission candidates by host-wide factory evidence ([7824541](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7824541825eb085ce1bdbf03d64aec3316c697de))
* **dispatcher:** name the factory run a journaled derived hold is audited by ([e65dd06](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e65dd06269e31302fb5d3b9086b34451f680b3dd))


### Refactoring

* **dispatcher:** split the derived availability record from its host-wide read ([d5d1cde](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d5d1cde2c206565ab4da0517d57ffbd87ea9584b))

## [0.204.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.203.3...v0.204.0) (2026-10-16)


### Features

* **headroom:** journal how fast the five-hour window is draining ([7e13fe0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7e13fe014b7dadaa9a40714a5721fad62ae5a58d))


### Bug Fixes

* **headroom:** attempt no drain projection where the floor settled the reading ([aeff814](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aeff8143d392ea14f5191c1903f72645c07a056c))
* **headroom:** write the drain rate on every assessment record, null included ([500010d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/500010db7f0182980f0479580132f98917d6038b))

## [0.203.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.203.2...v0.203.3) (2026-10-16)


### Bug Fixes

* attribute needs-human causes to the routing stage ([ab9a961](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab9a961ff47aec8d737d62efbc2ace43527d4ba0))
* read needs-human preservation from terminal stage events ([27d62e1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/27d62e19f9d7943bf13885141b501e353a6c3daa))

## [0.203.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.203.1...v0.203.2) (2026-10-16)


### Bug Fixes

* **workflow:** drop the engine's empty checkpoint commits from a first publication ([e15af4b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e15af4b86d5fdac4888df17a17d14efe12379366))
* **workflow:** drop the engine's empty commits in pr_refresh and carry the proof ([6ee78f9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ee78f9f4fca0c9d0d4a4b359d5cb9ffccbdca3a))
* **workflow:** drop the engine's empty commits on the republish merge path too ([d51c84d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d51c84d39269df44aa34f0e918041b40e1d1824d))

## [0.203.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.203.0...v0.203.1) (2026-10-16)


### Bug Fixes

* flatten the arming rejection with two tr operands (bd-ib-m4cspa) ([8af1d6b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8af1d6bac87bebd2d60e4cbf2a8bf7b37234a7fe))

## [0.203.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.202.2...v0.203.0) (2026-10-16)


### Features

* **dispatcher:** disarm auto-merge in pr_refresh before any rebase (bd-ib-3hpdvm) ([8680205](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86802055e96b79be8f7e9cf1955fbfa7aa4460fe))
* **dispatcher:** end an overtaken armed pull request blocked at merge-poll (bd-ib-3hpdvm) ([fd474df](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fd474df0662e59dadd3b33e625c77a77fe3c7dff))
* **dispatcher:** guard the merge-hold release against a live run and an unproved head (bd-ib-3hpdvm) ([3983dc3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3983dc339b1fe64b9644c6e0aa42ef162eeae386))
* **dispatcher:** record the non-convergence cause the refresh route ends on (bd-ib-3hpdvm) ([27ddefe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/27ddefe6310a48361bc0688913de149128e0ed47))
* **dispatcher:** record the overtaken arming and name its recovery chain (bd-ib-3hpdvm) ([be413c1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/be413c1ac06e6927c87d9b106c57dee92fbcd984))
* **dispatcher:** resume an armed, exited run at pr_refresh (bd-ib-3hpdvm) ([b01c48f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b01c48fcf0e68d9f030dc0987351c49e59721b98))
* **dispatcher:** route a rejected arming back to pr_refresh through pr_route (bd-ib-3hpdvm) ([871ef78](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/871ef786ddc9c6b4ab58ec7c01191911c3192b71))

## [0.202.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.202.1...v0.202.2) (2026-10-16)


### Bug Fixes

* prune an orphaned declaration whose script carries a bracket ([4c86863](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4c868638132a50c5b3460d26664b7c49590b9389))
* prune the edges a resumed run's orphaned nodes appear on ([1d46cdf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1d46cdf28c5054192bb276de3c738056c5e58b18))
* prune the resumed run's orphaned nodes from its derived graph ([326aedd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/326aedd75a45014f9874ba66a98e2a2d2b8dccd9))

## [0.202.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.202.0...v0.202.1) (2026-10-16)


### Bug Fixes

* find an exec-replaced pre-push hook at the publication limit ([e888ffe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e888ffe1e4605ca20768ecf5ec27fe6482118a45))
* name a repository hook that outlives its publication limit ([7b96b77](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7b96b776b74a06450e48ecabb8327d92aed3cef6))

## [0.202.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.8...v0.202.0) (2026-10-16)


### Features

* **dispatcher:** bound a passed reevaluation instant to one pass, not a busy loop ([3a9c753](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3a9c753b2d91dc316104189c8ba4bd757797650b))
* **dispatcher:** name the condition, node and reevaluation instant on a containment refusal ([950e8ba](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/950e8ba3f9907081ed5a5b483522481779aee678))
* **dispatcher:** require an eligible candidate for every reachable ACP node ([a020e5c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a020e5c528e310e1fb3ae1fafd93c3c4c226b4df))
* **dispatcher:** schedule the admission reevaluation an emptied chain waits for ([63010a9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/63010a9183b87b54d3efeb51ed7b83abc132f318))

## [0.201.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.7...v0.201.8) (2026-10-16)


### Bug Fixes

* **dispatcher:** announce the claude-cred-status credential fallback on stderr ([fbe9968](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fbe9968973cb4baf159fd1ee06e205683d352d31))
* **dispatcher:** probe the caam-selected credential slot in claude-cred-status ([1af0fb7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1af0fb70f9f1963bf2e3b485edd96f0df4cac76c))
* **dispatcher:** report the probed credential env var in claude-cred-status ([4e3fef5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4e3fef53e84490e8ef23d5494a8053df9b9fe026))

## [0.201.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.6...v0.201.7) (2026-10-16)


### Bug Fixes

* **fabro:** run the declared check suite in pr_refresh and publish_draft ([1d7c6d1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1d7c6d145072e5572a0f69ecbf3c709d83d45b71))

## [0.201.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.5...v0.201.6) (2026-10-16)


### Bug Fixes

* **dispatcher:** resolve the harness settings source at the clone root ([5f80f7e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f80f7ee5559d8fca9d7c4aa5cd0dac4b8b6bb1a))
* **dispatcher:** write the harness shell ceilings into the sandbox settings file ([b12f69a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b12f69ac9944faa504e764941581fcbd919b851a))

## [0.201.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.4...v0.201.5) (2026-10-16)


### Bug Fixes

* **dispatcher:** anchor a resume on a stall-cancel record between publication and capture ([166f28e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/166f28e888d2ccf0b3d9b937276055c6b4f1f354))
* **dispatcher:** fail a resume closed when a pull request's records cannot be read ([8aef86b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8aef86b9052855afdfb58959a6ee250480a0d8ce))
* **dispatcher:** let a proof record named by dispatch id outrank a cancel row ([da01e5d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da01e5d6c75d71fe2b9c628f210a51e122d49beb))
* **dispatcher:** name the rework-stage cancel in the nothing-to-anchor refusal ([5413930](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/54139304f172962156deb001cb57efc986c1f193))
* **dispatcher:** name the stall-cancel record as the source a resume entered at ([b52e806](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b52e8068099244ece24e9a8c439ac7e22576a12a))
* **dispatcher:** scope the cancel anchor to the item's latest journaled dispatch ([071bb65](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/071bb656172f3519fc349799af825d1f9b600208))

## [0.201.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.3...v0.201.4) (2026-10-16)


### Bug Fixes

* journal the Codex credential gate it did not apply, naming the routing ([8f4622b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f4622b6be2993e34f24dfa070020e33eec4f0e4))
* launch each adapter unbounded when no Codex credential is projected ([a43c1e7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a43c1e74920da667737cf5a27a3c2fd330a25d2d))
* route a built-in Codex adapter to Codex despite its digest key ([bd52508](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd525089d6f93d2beabe8dff210b458deba08383))
* scope the Codex credential gate to dispatches that route to Codex ([8027c21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8027c21c9510bad351c05e8f31ead5ff77bff163))
* scope the Codex telemetry projection to dispatches routing to Codex ([c218506](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c218506c231a19f88733032c959f88484c0000be))
* scope the post-claim Codex overlay leg to dispatches routing to Codex ([86d50d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86d50d54b64ea5f26cd9d23dc696bb419d3ecaa7))
* stop grading the Codex credential for an all-Claude dispatch ([10aa286](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/10aa286604e7377bd6c2e2fa4cca98ba0c755f31))

## [0.201.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.2...v0.201.3) (2026-10-16)


### Bug Fixes

* name the restored pre-refresh head in publish_draft's non-conflict refresh failure ([675ea41](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/675ea41e9bb47fff510d66353667c1ebf0dd5048))
* restore the pre-refresh head when publish_draft's refresh fails without a conflict ([e115425](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e115425d0b4fc88d7d71da2e8c6730df5382a67c))

## [0.201.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.1...v0.201.2) (2026-10-15)


### Bug Fixes

* **provider-limits:** attribute a ceiling to the candidate that ran ([54a6165](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/54a61658e7bf2a9271eb79ff9f456ff69b254e42))
* **provider-limits:** read the executed candidate off the factory run row ([9284a5a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9284a5a64ba358a52dcea073ef703a3687375f86))

## [0.201.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.201.0...v0.201.1) (2026-10-15)


### Bug Fixes

* republish the repaired head over this run's own published head (bd-ib-c435hh) ([e5ae93f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e5ae93faa1d3ac0335a750cbdb21d36a268944c2))

## [0.201.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.200.0...v0.201.0) (2026-10-15)


### Features

* **dispatcher:** label a fallback-bearing node from its selected candidate ([e91dc52](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e91dc52fd6499c0c34cb6bb207778383ccae2bf4))
* **dispatcher:** pass the repository and node entitlement labels on every launch ([19160db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/19160dbb1765fc82cec44de474591e35ee756a1b))
* **dispatcher:** stamp each run with its repository and candidate entitlement ([0f6e392](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0f6e39228c2dd3454622605eea37470ebb44e2b7))
* **fabro-port:** expose each run row's labels and repository origin ([c7040c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c7040c030fad09be613bcc37434e6f98c624cd1d))


### Bug Fixes

* route a failed pr_refresh to refresh_repair by removing its duplicate terminal arm (bd-ib-nyovwv) ([db4ff41](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db4ff414e8191e6d7e58763ace29223899826f72))

## [0.200.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.199.0...v0.200.0) (2026-10-15)


### Features

* **pointer:** name the carried_forward record that reached the merged head ([632ce55](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/632ce55214343b3bb76448e53be2ef1b6e2d14fa))
* **proof:** write the observation-scope record lines a carry-forward decision reads ([4fcea96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4fcea9660fb480cdcb49059af1c4f3ec6d1db738))
* **publication:** ready a draft for the head a carried_forward record names ([d424254](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d424254e2793b006780168311e21ec69beac8609))
* **refresh:** decide whether a refreshed head is still covered by the verified proof ([2c0f95f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c0f95f884a607e1f5bf77f18de6841db0a6067f))


### Bug Fixes

* keep a stall-cancelled dispatch out of the calibration non-convergence count ([9163a09](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9163a0945f379586350936709855922bd11b6b74))
* make a first stall release replayable without stealing a newer claim ([3762917](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/37629171cb2132de6ec8941d67d2b6e472227c70))
* name the daemon each sandbox-container record was read from ([558cf74](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/558cf74e5fdda89ec58a6a316ec27bb129b2c788))
* name the dispatch, factory, stage and publication on a stall-cancel record ([a933ff9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a933ff98f50ae2bab8d514d781bee6fd72ff1557))
* record an unaddressable factory daemon as unobserved ([9523de3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9523de3ceacab1c1f4e17dff51c04b3bfe84887f))
* release a first stall-watchdog cancel instead of stranding the item ([07e205b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/07e205bdddfab69443bd876000bc68469d7ccda4))
* rest a second consecutive stall-watchdog cancel for a human ([edd5d48](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/edd5d48da1bf87c5870088893f19b9541e06e660))
* route a stall cancel by the preceding dispatch, not a lifetime count ([bbe5ee9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bbe5ee9c43d631db35cc3720bfa7839a4887ed39))
* state on the cancel record when the published head could not be read ([c28fff6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c28fff68f5bea6c7cd6cb22c5d29f398ce7d24e8))
* stop reading a stall-watchdog cancel as factory non-convergence ([bb9d7b6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb9d7b65ee445050af6f8e5b5ddfad4ac94e36c0))
* stop the calibration pass counting a stall cancel as non-convergence ([7bfc392](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7bfc3925b3c7a213484daf74825a561453fde84d))
* sweep each factory host's own Docker daemon ([b42b01c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b42b01c18b583ac6a6026cac1eb35e191ab45eaf))

## [0.199.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.198.5...v0.199.0) (2026-10-15)


### Features

* reconcile a partial launch by its stable operation identity ([d9dabd8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d9dabd80c126bba6be03fea8c558cc456a6c209b))
* refuse an uncovered launch or completion as explicitly unmonitored ([a269d1b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a269d1bd8c93f4f4c6beab873a3f813024cf94c3))
* register a durable launch obligation at the real launch boundaries ([7578a8a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7578a8ad1bf80d1ecd5c000f84c97133cd67d8ba))

## [0.198.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.198.4...v0.198.5) (2026-10-15)


### Bug Fixes

* **dispatcher:** classify a Petri needs-human ending from its stage states ([4e27046](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4e27046e5505682fa2369eef7f6b63bc129be961))
* **dispatcher:** exclude the Petri terminal stage from causal attribution ([cbecffc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cbecffc71c67ed5262084024969a56633c271d5e))
* **dispatcher:** grade a Petri stage map by latest visit, not per entry ([0ea5b52](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0ea5b52823dc585643c33c38845aa18c0469bff0))

## [0.198.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.198.3...v0.198.4) (2026-10-15)


### Bug Fixes

* route a failed pr_refresh through refresh_repair to fix (bd-ib-5oc2d3) ([8c3d400](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8c3d400f752acfae0c13982d4e84e7f975af348c))

## [0.198.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.198.2...v0.198.3) (2026-10-15)


### Bug Fixes

* give the Petri sandbox clone a repository-local git identity ([ecce613](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ecce6134761ea18119d7c98a2f40fa42ac13d03b))

## [0.198.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.198.1...v0.198.2) (2026-10-15)


### Bug Fixes

* hide the projected Codex home from the run's own git worktree ([3211147](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3211147bc44b39c0ededc021465dbe9faf729010))
* hide the sandbox tmux state from the run's own git worktree ([1c1ed34](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1c1ed3419c362cfbec7a5fbb4583007510a1596a))

## [0.198.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.198.0...v0.198.1) (2026-10-15)


### Bug Fixes

* assess session headroom on the caam-selected projected slot (bd-ib-nzp5ln) ([9c5968f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9c5968f03788c3e2d696a81b5134cd52eb13d41f))
* read session headroom from the Messages API rate-limit header (bd-ib-nzp5ln) ([5b29530](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5b29530f9e569e303a04534b0584c1fe9b0ce0a6))

## [0.198.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.197.0...v0.198.0) (2026-10-15)


### Features

* count and render the migration's genesis writes ([748d2f7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/748d2f72a5de19cd55c6863760bfd66b062aaff0))
* create a live plan epic's genesis in the plan-record migration ([f075591](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f075591ec87956a2887335bad5d475263fb13b9c))
* refuse a migration genesis its read-back cannot confirm ([f31f09c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f31f09c5fa65e5e5a34d06a7f9e04c5478f94972))
* report a migration's already-chained epic as skipped ([8f81660](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f816606985f10756a5bcb7a478f10859d025e79))
* start a plan epic's authority chain at creation ([f30db90](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f30db90485176129d413dd17a3fe8e00394d680e))

## [0.197.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.21...v0.197.0) (2026-10-15)


### Features

* a zero session-headroom floor skips nothing and still measures ([4e4d66c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4e4d66cb1ecaec2eac9d8498ecc7033c864765af))
* assess projected Claude session headroom at admission ([d35ee15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d35ee15fbb3b24e4f8185ba8b8c0af3fc0400913))
* name the headroom assessment on a containment refusal ([b1ebe67](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b1ebe678d1be5e73fbc8f44b6eefd7d447a7864f))
* reference the headroom assessment from the per-node selection record ([83a30d7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/83a30d7f36353d49a0355ea772505403672df56e))
* skip a covered candidate below the session-headroom floor ([214db2b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/214db2b4d8a13664563e30bac7ad42b544e3ba79))


### Bug Fixes

* carry a structured node's resolved agent id onto its rebuilt primary ([4a4e771](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4a4e771afee6285f38c21f3d9afadb4d2fa09790))

## [0.196.21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.20...v0.196.21) (2026-10-14)


### Bug Fixes

* repair a conflicted draft refresh instead of failing closed ([5a06e84](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5a06e84b4ef8930b5132bf4e941bf16bd979edc3))
* repair a conflicted pr_refresh and budget the repair rounds apart ([837e91d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/837e91d28a8b40de1ce0c758d7b91401dfd7b44e))
* repair a refreshed head the repository gate rejects ([8342c3c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8342c3c5bf4e48835539af5fd575cf9eff3940f8))

## [0.196.20](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.19...v0.196.20) (2026-10-14)


### Bug Fixes

* fetch the dispatch base into every source-staged sandbox clone ([dddf8ce](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dddf8ce3854e96a4c015ea377b37e480b194c0af))

## [0.196.19](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.18...v0.196.19) (2026-10-14)


### Bug Fixes

* bound the disposition preamble so it fits its adapter's window ([1fdb024](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1fdb02475717f3d76f66c5544a051e33c1514fd9))
* keep the credential-use guard out of a sandbox-root run branch ([f89eae5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f89eae5282e15740688ffaeedd326c9629df5734))

## [0.196.18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.17...v0.196.18) (2026-10-14)


### Bug Fixes

* defer a still-pending master-CI run instead of failing it ([452fb24](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/452fb2438e430904f3b43bdfb64ad5bc8dad9171))
* end the watch at the fabro run call's return, not the thread's exit ([f760ca4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f760ca40805f8d0c02b174df46d741a4831e2a14))
* journal every sandbox container the sweep removed or spared ([6a2f144](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6a2f144f34afdf3e4a2349e4c2c0e15cce8aa6c7))
* keep a committed master-CI waiver ahead of the bounded wait ([ec98b63](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ec98b63cf1cbc5475a6aa487122dfce302990c6c))
* poll the latest master-CI run for a verdict instead of deferring at once ([44aebf6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/44aebf6a3316f22b727deccb03f4771ca3b8326f))
* print one master-CI progress line per pending poll ([894d8f3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/894d8f3dbe8cef32e7fafc79f2f681e04b9823cf))
* reclaim sandbox containers inside the reconciliation pass ([9a91430](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a91430337d0a83c8d533f54c5030901bebfee42))
* sweep the sandbox containers of terminal factory runs ([49505b8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/49505b8412b8a0497f099eebe361c3118df47832))
* word the master-CI deferral as not-yet-concluded, not as a failure ([9ae26e7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9ae26e7d24ccf80681b37954d6046e945f69a6e4))

## [0.196.17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.16...v0.196.17) (2026-10-14)


### Bug Fixes

* journal the checkout head and the fetched origin head of a staged run ([4567452](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/456745278ec7d7cabd95cf4bc42960bef29e90e2))
* stage the Fabro source branch at the fetched default-branch head ([34c07f5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/34c07f5966be63149e7328bd9664a07abe2a456e))

## [0.196.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.15...v0.196.16) (2026-10-14)


### Bug Fixes

* never reclaim a publish branch before the capacity decision ([9c0bcf4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9c0bcf41511de287cde6753b634c54dba3f105d9))
* reclaim a stale publish branch from the launch, not the wall ([95bae46](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/95bae46e2d799ad48fd8adaf24d9536b7081e818))

## [0.196.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.14...v0.196.15) (2026-10-14)


### Bug Fixes

* read the client's terminal sentinel before declaring a run unobservable ([84cc969](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/84cc9695eda1623f65a7799be050c0327f689667))
* reconcile successful runs after client transport failure ([a27d551](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a27d551339ff6815135f2980d97585d4342b5443))
* retain claims and journal exhausted run reattachment ([203a183](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/203a18345af24e2811f58b7593679dbf63241b26))
* retry unanswered run inspections within a bounded window ([aeb4913](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aeb491314a76a61d774141f05595bf9940cb5cda))
* supervise a bound run after its client stream drops ([2c06fc5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c06fc5daeaa9ea2830807066c3971c1e8b7e6bc))

## [0.196.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.13...v0.196.14) (2026-10-14)


### Bug Fixes

* **dispatcher:** name a bound run the factory no longer holds as a disappearance ([25bef66](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/25bef66718b0e871d4f1f8ac1d5459f285634237))
* **dispatcher:** poll a bound watchdog run by its id instead of listing the factory ([93dcf35](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/93dcf35395d52a83e01234bab532942184cab2dc))
* **dispatcher:** treat an unreadable per-run watchdog read as unobservable ([a0a1ce2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a0a1ce2b808c25bc1e10f432c75551f0ac50ed93))

## [0.196.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.12...v0.196.13) (2026-10-14)


### Bug Fixes

* keep the native-status remap from crashing on a malformed live rank ([ca7852d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca7852da5d27cebbfe2973a1af0d0e40521a6f52))
* report the malformed live rank the dispatch pre-flight tolerates ([b37c38f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b37c38fa2aea51e5f7564edd2a97183bf90bca23))

## [0.196.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.11...v0.196.12) (2026-10-14)


### Bug Fixes

* resolve the project's own repository identity from its origin remote ([a9e4b35](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a9e4b35fd2794f8551934febf432640e1699997c))

## [0.196.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.10...v0.196.11) (2026-10-14)


### Bug Fixes

* tolerate disappearing workflow payload files ([105ea43](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/105ea433edd3388fd17b8ebb55b796bb53420235))

## [0.196.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.9...v0.196.10) (2026-10-14)


### Bug Fixes

* observe running session gates without status subprocesses ([a607c59](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a607c5957beb13466ca61cf25ec6bb0353435f31))
* report unreaped gate exits without a verdict ([af0a9ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/af0a9acd180ac40841367b2c932fc7b48af76889))
* retain gate verdicts published during process exit ([7901cc8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7901cc83be2ddbb8a3db1f101f26bc6a55759fea))
* stop gate observations at the shared wait deadline ([13ec6c4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/13ec6c4e70ae984022b8e5ddacaf9a98c7b07296))

## [0.196.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.8...v0.196.9) (2026-10-14)


### Bug Fixes

* supply published-head provenance to resumed runs ([d8f0291](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d8f0291879b274f01eea29d7bf0df2d4fcb1c4b8))

## [0.196.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.7...v0.196.8) (2026-10-14)


### Bug Fixes

* preserve dispatch watch across transient ledger read failures ([327d596](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/327d59643d5d1fb4730b33015b0102ba16c5eade))

## [0.196.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.6...v0.196.7) (2026-10-14)


### Bug Fixes

* name safe source-checkout recovery before staging ([366c694](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/366c694d0e7ceb02e1840146b7702048681ee37f))
* stage Fabro from an origin-proven disposable worktree ([27631a4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/27631a436b790996d27aae85e805c15b928432b1))

## [0.196.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.5...v0.196.6) (2026-10-14)


### Bug Fixes

* **workflow:** mint the push credential at push time in every script push ([505beed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/505beed479cbbce271905ab000fd4eaefe9caf95))

## [0.196.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.4...v0.196.5) (2026-10-14)


### Bug Fixes

* make GitHub auth support archives deterministic ([720709a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/720709a88ec67c86fb6ad7eccd59b0c6f1668367))

## [0.196.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.3...v0.196.4) (2026-10-14)


### Bug Fixes

* **watchdog:** a stale heartbeat no longer masks the Fabro event stream ([317a94d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/317a94d1270349c8346d593f2ec8019dddd051d0))

## [0.196.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.2...v0.196.3) (2026-10-14)


### Bug Fixes

* **workflow:** bound and redact the reported preservation push error ([77481f6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/77481f61886247af05f07bf3e5c2901f14619c17))
* **workflow:** report the needs-human preservation push error ([b493a76](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b493a7683375b18a62e8d6f2ffc683ae9b016849))

## [0.196.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.1...v0.196.2) (2026-10-14)


### Bug Fixes

* **needs-human:** name the preservation ref by the dispatch's own correlation id on both engines ([1ed7882](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ed7882142c751fdcb02241e83d6cd453578552d))

## [0.196.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.196.0...v0.196.1) (2026-10-13)


### Bug Fixes

* **session-wait:** keep waiting when a gate-status probe is reaped by its own budget ([6af6ba4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6af6ba4f411513a833d4bffa8e2e1e7a9b986615))

## [0.196.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.195.0...v0.196.0) (2026-10-13)


### Features

* **plan:** keep legacy pointers readable and make plan diagnosis read-only ([ef082e7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ef082e7ce2ee4a92708bf3409572dce911bb8d6e))
* **plan:** preserve the original result budget across every pointer writer ([bd63fe4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd63fe413865a7e908d80c797f3dc9e7aecfaed3))
* **plan:** require typed causal recovery to continue an expired obligation ([f4aab3e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f4aab3ed3ba9cb3bea1c086737cba9ff4057c09e))
* **plan:** resume reports durable progress and withholds exhausted dispatch ([a8f59a4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8f59a445e6956ce5111681200e1b696d934b814))

## [0.195.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.194.4...v0.195.0) (2026-10-13)


### Features

* **dispatcher:** refuse a publication adapter override before claim ([4ce1b9d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4ce1b9d31eeafe946b3221bfe2c9d3a43d1cadb8))
* **dispatcher:** render the publication title and body the pr stage applies ([b440324](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4403242b3420205eb654a48f4b9d07ba5931e73))
* **workflow:** script the implementation PR refresh and publication stages ([fed9105](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fed9105906be8da9ce3e5b68bd941b45c59ec2f0))


### Bug Fixes

* **dispatcher:** normalize a legacy pr resume entry to pr_refresh ([4cc437b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4cc437b576d7f9e5224d77eeb4dbe4a5eb36ac70))
* **dispatcher:** scope the dispatch-candidate read to the selected workflow ([0475b13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0475b130e1688dfae82a2d21da52c64e7dc49983))
* **workflow:** bind publication arming to the proof-verified head ([e73394d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e73394d969e71363edabd2558a2466a1e1613ef8))

## [0.194.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.194.3...v0.194.4) (2026-10-13)


### Bug Fixes

* **factory:** name the open Red commit in a timed-out stage's needs-human reason ([3a0afe2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3a0afe2c89be2e5b02e9b044da7f4cca4ebb123e))

## [0.194.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.194.2...v0.194.3) (2026-10-13)


### Bug Fixes

* **dispatcher:** root the sandbox's sibling clones outside the target clone ([5d0f6ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5d0f6ed389afb062d5086b5c9a367189f2ab2469))

## [0.194.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.194.1...v0.194.2) (2026-10-13)


### Bug Fixes

* **acp:** price every model identity this repository renders ([27812a9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/27812a9a77386c06551b7d8b30249f84438f0070))

## [0.194.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.194.0...v0.194.1) (2026-10-13)


### Bug Fixes

* **plan-epoch:** discard the predecessor a reconciled partial write leaks ([07694e2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/07694e29767968fb7733bff45cebc00f7743308a))

## [0.194.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.193.0...v0.194.0) (2026-10-13)


### Features

* carry the event kind in the transition payload, not only in the comment ([c6c779d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6c779db62e339ad88a70ec685af3e88f09f6642))
* keep a long-lived chain at two live tokens and a constant-size payload ([a345b38](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a345b381b28a120bdd695ee211a18c32ecaaf43f))
* let only the sanctioned genesis write start an epic's authority chain ([3d0d923](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d0d9234379098849c59ddf9c918ae2ed9f27f43))
* model the server's token verbs faithfully in the beads seam ([7fd3f89](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7fd3f8961329bb4c3efa91708cb38ba20c8e12bf))
* recover a retried operation's original transition instead of repeating it ([876a49c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/876a49ceb1baf88b16500e2ebc7cec32847f2ed8))
* report and reconcile a partial write before authorizing a dispatch ([0de96cb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0de96cb522500e82d1f48df59cb67631b16779e4))
* serialize plan authority transitions on the server's conditional close ([93af88b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/93af88b3438f5f3c1bc59884ac8a5747badd16d7))


### Bug Fixes

* give a pane probe a read budget that outlasts its wait ([d006c9d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d006c9dc0fc0cc3b671ec479719557b2fa453d83))
* keep a candidate standing when a won close could not be read back ([2e2d1bc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e2d1bc3b17a6a9543509bda7d2036bc089aa38a))
* **provider-limits:** carry every measured provider-limit built-in signature ([a5d10e6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a5d10e6afb136cc4bc154c5c13018e3bbe379ca9))
* **provider-limits:** detect every measured Claude provider-limit sentence ([7e33da2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7e33da23af517b870a273b21b8f18616ca8714ab))
* **provider-limits:** parse the Codex usage-limit token as a JSON field ([d759c5a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d759c5a81805ef14f28ed2d0702e0434ddff9c82))
* return the deadline outcome for a lone hung pane wait ([adc45f4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/adc45f473fe02583ed9ba03c297b1b1d524c6eec))

## [0.193.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.192.0...v0.193.0) (2026-10-13)


### Features

* **plan-records:** report a malformed plan-continuation ruling on an open live plan (bd-ib-7iyfo5) ([3d51ded](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d51ded515de28dc94ccb40427f7dcf4506832ab))

## [0.192.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.191.0...v0.192.0) (2026-10-13)


### Features

* report a plan-continuation ruling lacking its until: line ([748137a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/748137aa420f0f892953cad0bc1c0b31069faad8))
* report a revocation lacking its by: line and stay silent otherwise ([8ba8b48](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ba8b4815c962033b6ce9149207919b05a2c1599))
* report every missing line and a sixth line on an authorized ruling ([8ab54cd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ab54cd90fa3ae681762a30ccdb444ec1b939516))

## [0.191.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.190.3...v0.191.0) (2026-10-13)


### Features

* **session-wait:** give each uncertain pane end its own outcome ([7eee213](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7eee2130efb68178c30292f88eb2e202c451f765))
* **session-wait:** give each uncertain pane end its own outcome ([426481e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/426481ee9af0b681a78fd9505159c604de83f453))
* **session-wait:** let a finished gate wake a wait past a hung pane ([07d3771](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/07d3771594ee769e9d74471aa539923ba535e75b))
* **session-wait:** observe a Herdr pane's actual non-working state ([45f0df1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/45f0df194510b267e750744a37e51acdeccd99a7))
* **session-wait:** return a Herdr pane's actual non-working state ([5108106](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5108106450ad95a30fcab32fe11efe1356c51208))
* **session-wait:** return a Herdr pane's actual non-working state ([d0fdf41](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d0fdf4163c7043983c859f0ac62f363741ae82ce))
* **session-wait:** return a Herdr pane's actual non-working state ([0dd80a4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0dd80a4e06c07de09b93877b3563c6c0ce320cd2))


### Bug Fixes

* **session-wait:** spend one deadline on freezing panes and on waiting ([c4a2d9e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c4a2d9e737624a25a00f39d18d6d8f2e4efb99a5))

## [0.190.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.190.2...v0.190.3) (2026-10-13)


### Bug Fixes

* journal which source supplied each dispatch's sandbox image ([708a2be](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/708a2be6572dd6593a26c6d5690b64e29b751be0))
* make the environment catalog the one source of the sandbox image ([9d15f96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9d15f968a45451b308dd7df752a98537e8090c11))

## [0.190.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.190.1...v0.190.2) (2026-10-13)


### Bug Fixes

* **plan:** resolve the project's own repository from livespec.primaryPath in a worktree (bd-ib-bqmrvq) ([e833f5b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e833f5b0cf83e5b1d63e08321d022ba13fc8509c))

## [0.190.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.190.0...v0.190.1) (2026-10-13)


### Bug Fixes

* exclude the gh-refresh bundle from the run's git worktree ([8f03d9b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f03d9be5e282e2c6e69fcf8b9ccdb9c4173139f))
* exclude the gh-refresh payload from the run's git worktree too ([1db7ff4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1db7ff4503614710e599bc0b44a7032e9219eedd))
* normalize the gh-refresh bundle path before the worktree comparison ([3d0bc55](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d0bc5566f0f98416cd541b0f8b451c408e12bf5))

## [0.190.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.189.0...v0.190.0) (2026-10-13)


### Features

* **dispatcher:** derive the gate's providers from the resolved adapters ([b1a21d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b1a21d558e524275273f6406a74928931a0694f0))
* **dispatcher:** refuse admission only on a covered rendered candidate ([4b39c48](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4b39c48f790003d794b97177252b25c669bee0d0))
* **dispatcher:** resolve the dispatch's rendered candidates once per pass ([b823477](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b823477a8721c348c2f16383cf342dad517db952))
* **dispatcher:** scope the legacy provider gate to rendered candidates ([85776f5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/85776f5c46eda527b36378c1ff69a1e3b6325c67))


### Bug Fixes

* commit the needs-human preserved tree without the pre-commit check suite ([c62fbf7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c62fbf7ff70170a4c8b7e5f1381d8137e83b3d54))
* push the needs-human preservation ref without the pre-push check suite ([bb6ea6b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb6ea6b6e0ffbe1e454d4ac7fa461031928a7387))

## [0.189.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.188.3...v0.189.0) (2026-10-12)


### Features

* continue plans under authorized rulings ([1e65dba](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1e65dba1b9a8a7e1fd08c372c4df50b4f09bf072))
* reconcile live plan pointers before continuation ([12f5760](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/12f576086bcb6e160c2fe0c548713813dc08ce82))
* record continuation rulings through scope events ([a5be141](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a5be1417c9b09254303b94adc516da52c050d2be))
* validate tracked plan action writers ([0ad4dbe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0ad4dbe72abf9a3e8eb4dbb7758ae5e557404873))


### Bug Fixes

* admit only readable epoch and handoff-count budget fields ([64b536e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/64b536e8c51133b848cadd5d7ebf945662d9fc8a))
* advance stale plan resumes safely ([4658dfc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4658dfc4d87fc3f792c0ca226d55f3fd0f9ddbd6))
* **dispatcher:** default the host stall window to 7200 seconds ([0fa8148](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0fa81486947d47c02c58398d170ee11eba726ed2))
* **dispatcher:** name the stall window's layer on the cancel row ([a4b4fbb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a4b4fbb623b919b1651ed8e5101689f19f31f72a))
* **dispatcher:** resolve the host stall window from configuration ([d5de62f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d5de62f7da4f9d98cbb9446794940a9dc3f8b32b))
* enforce plan continuation preconditions ([aafdf52](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aafdf52c1ca90a63da9ac149db2ebf2341d6fb13))
* fail the duplicate-dispatch guard closed on an unobservable factory ([5fdfb76](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5fdfb7665fb6afd076221acafa6f34ea2da7ed75))
* persist the satisfied-pointer advance and derive the plan-level legs ([0510e5c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0510e5cdf70ab4bb5cda5ae12f88297b24f01d0e))
* require the attended marker to be a continuation ruling's last line ([aad5bde](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aad5bde05dc4720693c79025748fcf2402f59f68))

## [0.188.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.188.2...v0.188.3) (2026-10-12)


### Bug Fixes

* skip check-master-ci-green in a sandbox-exempt checkout ([33fcdea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/33fcdea41b0f9d68d5a7998800b9273f3838df13))

## [0.188.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.188.1...v0.188.2) (2026-10-12)


### Bug Fixes

* **dispatcher:** carry the provider ceiling and its vendor through the terminal ([3f494d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f494d651322bbdf0c523066d200f2affb77c687))
* **dispatcher:** claim preservation and a pending question only on evidence ([76778b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/76778b4fd57bdbaea2c0232214dde0369b434b16))
* **dispatcher:** classify a backgrounded ACP tool call as a transport fault ([d8e1cd8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d8e1cd813f07864dd57fff49c6cefa878bfa0b38))
* **dispatcher:** name the causal stage and cause at the needs_human terminal ([4ed3db2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4ed3db2d613a101f2bb474771849ec0d38985051))
* **dispatcher:** persist the needs-human causal fault on the item ([e7a0795](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7a07953a0086d844cd047b663501de8adb6443f))
* **dispatcher:** read the needs-human terminal from its native checkpoint ([657486f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/657486f20f2d499a4d7ec192c1f9e26f128f8dfb))
* **dispatcher:** require ACP evidence before naming a turn timeout ([ff889c4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ff889c4f190fa5070d4b565d3cdc1064d2bd3012))
* **dispatcher:** route the needs-human escalation stderr by its ending ([f0ab84d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f0ab84d038b11b63e712cf6ecdc94441e19d82eb))
* **dispatcher:** stop claiming a preserved ref the needs_human push never wrote ([d9b0d6a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d9b0d6ad734689fa28c6bc2e565b237b263b10fb))

## [0.188.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.188.0...v0.188.1) (2026-10-12)


### Bug Fixes

* survive a default branch that moves its workflow files mid-publication (bd-ib-cvge) ([a500dc5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a500dc56bd0b287ffaebd35c2d81bedfe41f38f0))

## [0.188.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.187.1...v0.188.0) (2026-10-12)


### Features

* **session-wait:** bound all probes by one deadline ([f28e323](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f28e3239f5a82d79da6cce5e4443859aafc18e59))
* **session-wait:** enforce the shared deadline through cancellation ([391f758](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/391f7586ff345cbe08a10c48b92b4fd15d7357c8))
* **session-wait:** expose the bounded wait CLI as a host entry point ([d637ceb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d637cebc01026058e1501c3cc7dad776a634ed53))
* **session-wait:** persist inventory and receipt acknowledgement ([44eefc9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/44eefc9a8210e31bb563b5d6b19cfb0a8a2dcdef))
* **session-wait:** wake on the first completed gate ([fd7618a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fd7618aa5e21c74e313e77e5f3725731d2133de5))


### Bug Fixes

* **session-wait:** keep unreadable records visible and wait identities closed ([ff374f1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ff374f1014bff15cfbf2dcca6a9e09ef73f6229b))
* **session-wait:** survive a probe task that wins the race against cancel ([bb752aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb752aa97a56fe8cf7cd4bd09af4962e19685e90))

## [0.187.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.187.0...v0.187.1) (2026-10-12)


### Bug Fixes

* **fabro:** release the janitor check-suite evaluation for the Petri-era engine ([8ea22cf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8ea22cf0dd1a8a5d164ae8495443c24c8eaf4178))

## [0.187.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.186.1...v0.187.0) (2026-10-11)


### Features

* **dispatcher:** route sandbox git pushes through the refreshing gh wrapper ([32fe260](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/32fe2607c88e4565dbfdc84a852d445aadb180fe))

## [0.186.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.186.0...v0.186.1) (2026-10-11)


### Bug Fixes

* **fabro-port:** define the two facts status carries in the module docstring ([847b99e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/847b99e93830d1cc01f948000b75fa004f92e1ed))
* **fabro-port:** report a server refusal's own HTTP status ([a8c596c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8c596c99ecd672fddd45cb81b2b0166cb6aa98a))
* **fabro-port:** reserve status 0 for an exchange no response arrived for ([2131fb1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2131fb13912d3e53e6b14e70fd4e24fc0b0c45f8))

## [0.186.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.185.0...v0.186.0) (2026-10-11)


### Features

* **dispatcher:** pass a factory's declared environment to fabro run ([f696153](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f6961530c3d2818b3e2579f0165c1dd55b5e0bc9))
* **dispatcher:** read a factory's declared sandbox environment id ([39a5c0a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/39a5c0ae2b7eeb00aa8bc34a7c2e189fa8e0b98a))
* **dispatcher:** refuse an unusable factory environment before claim ([b401133](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4011331a3d0f21f4e03ece6c43de8af2895bec1))

## [0.185.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.184.0...v0.185.0) (2026-10-11)


### Features

* decide run_turn observability from factory configuration ([a6998ba](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a6998ba1060ca65c5cafdcf6dc9b6ac3dcb61597))


### Bug Fixes

* attribute run_turn exports per dispatch ([6c54eb4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6c54eb4184d397cedf86233184d86f1483d51065))
* separate an unreadable configuration from a remote factory in the run_turn guard ([d2f4ef9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d2f4ef96cacccc56de782bc0f334990abdadf0e6))

## [0.184.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.183.0...v0.184.0) (2026-10-11)


### Features

* derive a dispatch span identity from the dispatch id ([3041360](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3041360a3c6e1bda07489d9ee40458592409fd73))
* emit one dispatch span per dispatch into the enrich egress path ([64b3307](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/64b3307404ac7ee28997c6cd555c0f8119a82467))
* label every `fabro run` with its dispatch's correlation triple ([d0ac458](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d0ac458beaf5b9713da8b3e1079ad416c92cef78))
* leave an unpassable correlation value out of the run argv ([d71eac7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d71eac772b3f2e21d666c7fcafae4a5100f0caba))
* parent the factory run on the dispatch span via TRACEPARENT ([6ec2743](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ec274384d73c1791bdbdfac16e65eb7be8d04a8))
* project the dispatch span identity as a W3C traceparent ([b7cf15a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b7cf15afb297310fc2883f59a51bc9508e53d666))
* render the dispatch's own OTLP span ([a872a5f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a872a5f1f47bc3414bcc13f30dfe7e78f069de9e))

## [0.183.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.182.1...v0.183.0) (2026-10-11)


### Features

* admit attributed size exceptions ([12dcd96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/12dcd96217cada75066a1d1c24e54899fa7cf8d4))
* enforce the consensus first-cut ceiling ([3c956e9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3c956e93a809a72401041d1d551bc6099d20a940))
* preserve admission within the size ceiling ([ec7af5b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ec7af5bb8480e9ca9e747f262d4843c8de033ae4))
* preserve admission without a size ceiling ([3ab0111](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ab01110312bcee83f558ba7eee562cda648b4d4))
* refuse invalid adopted assertion ceilings ([6c29142](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6c291428903832d263b8b70b3258ba2e60f9d769))
* reject malformed size exceptions ([47d4fe9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/47d4fe983af715c5f3796c1d35c0fdfca5572fb0))
* route unjustified oversized work to backlog ([1d8c1b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1d8c1b1f790fa4257a908d599e4dbd9fac74b0bd))


### Bug Fixes

* guard public factory-size entry paths ([d7d1bba](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d7d1bbab8f0d00ec13858360d25c59ce9874a411))
* isolate factory-size admission telemetry ([a56d3c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a56d3c015d0548f5bf84733a6f5f445537be066f))
* refuse factory-wide conditions before the size gate ([e4b5c21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e4b5c21116d25f239c00c6f219a79cf8a2e84330))
* refuse invalid ceilings at every entry ([6145b17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6145b1785bc909466b79c0f9516569fbb7d8c1fd))

## [0.182.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.182.0...v0.182.1) (2026-10-11)


### Bug Fixes

* read the serving Fabro build from `fabro version --json` ([6a8e35c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6a8e35c1649e6d50b932d24c7ef5f23bd385608f))

## [0.182.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.181.5...v0.182.0) (2026-10-11)


### Features

* admit the 0.254 carrier visibly until its deadline and no longer ([bf10a95](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bf10a958573fd4cfec13d6473f8240bcd0805628))
* fail closed on a stale Fabro release observation ([e88f2ad](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e88f2adca64b1a75fe5ad5c38a51e3b2fda7056b))
* name the no-release-tag-ancestor currency condition in its own right ([a4c4fe6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a4c4fe6d560bf6813c7037af961d3627ccb59bc5))
* order the Fabro currency window by release publication time ([f0da214](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f0da214d69275d52c22d61f776afdb5930a4fa87))
* refuse a dispatch whose Fabro base is out of the currency window ([aa93b6a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aa93b6aa43cf4123cbdeb956cb2b8258aa1f049e))


### Bug Fixes

* let the Fabro base resolve beyond the forty newest published releases ([4f85ccf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4f85ccf57fe329de54ddeb5d412d09408d3eb473))
* send the Fabro releases read as a GET rather than a create-release POST ([ddb1467](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ddb1467f880ca31d9462e5da3f7cb31714e1298a))

## [0.181.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.181.4...v0.181.5) (2026-10-11)


### Bug Fixes

* **otel:** admit the Petri acp turn, usage and context attributes ([e7c6373](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7c6373c3dfc371c357711b5310594ba6c3f2263))
* **otel:** admit the Petri fabro node, firing and attempt attributes ([adedabc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/adedabc6652ed21403a9a924bd112fb8ba9a28e5))
* **otel:** admit the Petri run_turn command/env/status attributes ([8aefe0c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8aefe0c97d652401dae1da450e3f7332a1a16aa4))
* **otel:** scrub Petri run_turn.command as the 0.254 command attr ([1f8a277](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1f8a277b07626a29b79eb43f4f896f0821edb6d2))

## [0.181.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.181.3...v0.181.4) (2026-10-11)


### Bug Fixes

* name a Petri package graph relative to its package ([2eec1b2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2eec1b2bdfd83fdf52e890608cbc3b9a28848425))
* tell the overlay which client build a dispatch resolved ([496a760](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/496a76048b972a773ba211e938878cd285212bac))

## [0.181.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.181.2...v0.181.3) (2026-10-10)


### Bug Fixes

* journal publish draft base refresh ([0fb5070](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0fb5070d0188e50fdb29616c2f40ac102e9eff29))
* preserve published tip across draft refresh ([8861c13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8861c13f75cfa31e8bea03f650a95ef658f197ab))
* refresh draft publish base before push ([db1430a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db1430a19d6a4675e6040fd2099db580328a78a3))
* refuse divergent draft branch before refresh ([6cd6944](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6cd6944ed176bec6c379a30723bc85a41434602f))
* refuse run-owned workflow publication ([e9d1452](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e9d1452d53a485f4a3086504d774cb3ac9599f58))
* report failed needs-human preservation ([cf45baa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cf45baa7a249a2d5f77e7a7654cc36de818828f6))

## [0.181.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.181.1...v0.181.2) (2026-10-10)


### Bug Fixes

* launch Petri workflows from their package ([7241054](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7241054bcfe08cb02ad86c23f50e2e38035faafd))
* preserve pinned Fabro overlay launches ([81e38c8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/81e38c8e45510136156226dfe7fdd5b1a350af80))

## [0.181.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.181.0...v0.181.1) (2026-10-10)


### Bug Fixes

* **dispatcher:** address native secret candidate grammar ([ac16784](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac16784b33b1f4a45293a0a0f986cd9aea9e6d4d))

## [0.181.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.180.4...v0.181.0) (2026-10-10)


### Features

* **dispatcher:** hand a factory vault its credential on stdin only (bd-ib-4ipmub) ([a0055d4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a0055d45967392fae03d1204275d497b00cdcb13))
* **dispatcher:** journal each vault store so a rotation is observable (bd-ib-4ipmub) ([3d2b23e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d2b23e36fe7b7a49330ddb0377af0b3a539d3b3))
* **dispatcher:** resolve each required worker credential from the factory vault (bd-ib-4ipmub) ([0dbf7fd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0dbf7fd1d5c05ca3f6d0bd3c8abb528f2d06d5ec))
* **dispatcher:** route projected credentials through native Fabro secrets (bd-ib-4ipmub) ([5af66b6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5af66b67e996393f01f02dfa7392d9899462fa9b))


### Bug Fixes

* **dispatcher:** clean overlay on routing refusal (bd-ib-4ipmub) ([268ced3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/268ced36c418432f7118acff511ea7c69a656398))
* **dispatcher:** isolate launch guard regression harness (bd-ib-4ipmub) ([e4e21e9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e4e21e9fbd5613dc3817184ac627b3f6f2c1af84))
* **dispatcher:** isolate native secret launches (bd-ib-4ipmub) ([3c231f0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3c231f09282b5eee2d8e21031d4f1ebc89ed199b))
* **dispatcher:** reject unsafe native secret launches (bd-ib-4ipmub) ([e033136](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e0331369c0ca735ae8c6405b911fbde0307f42cf))
* **dispatcher:** serialize native secret launch snapshots (bd-ib-4ipmub) ([aa38d59](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aa38d59f4d8fd79ad1eec912ee66a9e3efd4e3cf))

## [0.180.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.180.3...v0.180.4) (2026-10-09)


### Bug Fixes

* **dispatcher:** guard every destructive orphan route ([757a50a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/757a50afe7745d3e129196628721321ade2a52da))
* **dispatcher:** journal the declined supersession under its own hold reason ([0f22770](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0f22770173cb3cadc6f6429fc6f878d533dff4dc))
* **dispatcher:** keep cancelling a genuinely superseded factory run ([668c182](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/668c1820683b2e1b76dffd9c6e21c6db9301247d))
* **dispatcher:** recheck supersession at cancel boundary ([d2c77ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d2c77ace909ff4d385e5ff5511779a9e9f7232af))
* **dispatcher:** stop the orphan sweep cancelling a run newer than its snapshot ([e4b5262](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e4b52626bd08e295857fec40afd64a85e778f9b7))

## [0.180.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.180.2...v0.180.3) (2026-10-09)


### Bug Fixes

* **dispatcher:** group stage journaling policy ([7951fed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7951fedbf36bf15424eb8f90bec3f4453e0f1154))
* **dispatcher:** journal a retention write failure and change nothing else ([4da457b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4da457bf6fde317eda2ee0ee65075aa3416dcba0))
* **dispatcher:** never overwrite a retained janitor-output artifact ([72130d2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/72130d27c339734efeee8e9abbfdc71af66be186))
* **dispatcher:** retain a failed post-merge janitor's complete output ([c31d3a2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c31d3a20ba14df0417f8ee5f501468eacf71f4f8))
* **dispatcher:** retain nothing for a green janitor ([6060e3e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6060e3e0317d8af8643beaaa00ee4788a10aa747))

## [0.180.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.180.1...v0.180.2) (2026-10-09)


### Bug Fixes

* **dispatcher:** blame connection.prefix only for a config the loader read ([67c25a1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/67c25a15f59260ca7b4a498f3f324aa16229b672))
* **dispatcher:** name the absent .livespec.jsonc in the reconcile --repo refusal ([5f17710](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f17710f4216b043125c5efd9c188cbe3094f898))
* **dispatcher:** refuse a reconcile-merged --repo value that is not a directory ([62212aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/62212aa1ed3a74d9afe0a5392b75f21485a55a39))

## [0.180.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.180.0...v0.180.1) (2026-10-09)


### Bug Fixes

* **dispatcher:** refuse an adapter command carrying a line break by name ([607c276](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/607c276d67cd075eadab76883c3ef70a6ffe168c))
* **dispatcher:** render a quote-bearing adapter command as DOT escString ([547456a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/547456a77910fc3a446606e1d1da481203f0c841))
* **dispatcher:** report the unescaped adapter command in the dispatch record ([f4eeabe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f4eeabef794d207d02312f4d141343bfa8f3f726))

## [0.180.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.179.1...v0.180.0) (2026-10-09)


### Features

* **plan:** authoritative typed result observations report satisfaction ([647415f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/647415f86655e65eb11f16c1dc5ba492efbbcd1a))
* **plan:** the result reader reports an observable unmet target as unsatisfied ([7061d02](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7061d0289b0bdcea2400886cbd66637a312dd7a7))
* **plan:** the result reader reports failed observations as unobservable ([30be67d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/30be67db4df97b8887c0444f03212666d3e07c78))


### Bug Fixes

* **plan:** a remote blob read asks for the exact branch and path requested ([a4fe52f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a4fe52fccc138f43be40e95a964a98366618ea9f))
* **plan:** a verified-proof identity names the assertions it requested ([b4f5a5d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4f5a5d3fbc56ab86b3ed2781ae5c0d0e647254c))
* **plan:** a verified-proof read applies the existing host-leg evidence rules ([90f48e7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/90f48e75a5370d2b95b1d2500f67e0f92fcfad1b))
* **plan:** an ordinary factory proof declares its build as a publish-branch head ([b7d500d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b7d500dfa7ae77dc7d038574dbfebe4347b1bbad))
* **plan:** every rendering of an object identity still reaches a verdict ([ad44131](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad441318b220a89dc02bdf50b6ebd773163e11f5))
* **plan:** malformed forge evidence is unobservable, not a confident negative ([852d209](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/852d209a7474fd5a8334847a5f33fc093c2433c5))
* **plan:** present-but-malformed audit evidence is unobservable ([a940f0b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a940f0b4c6b0b2226af42d98bd720795e4f7e72f))
* **plan:** the verified-proof read applies both evidence rules in full ([39b5883](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/39b5883fbfc88d46b8d19754ca9198d3706b4a8c))

## [0.179.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.179.0...v0.179.1) (2026-10-09)


### Bug Fixes

* **plan:** accept evidence postdating every REPORTED child status change (bd-ib-0pf5) ([6d0d4b5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6d0d4b581f510edf756e280f357382285b55067d))
* **plan:** bind completeness-review evidence to the child set it reviewed (bd-ib-0pf5) ([2115ce8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2115ce8e2245477900fdfa88d3c6a4b11aba9fed))
* **plan:** commission a fresh review when every recorded one is stale (bd-ib-0pf5) ([5b9c394](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5b9c3948fd912b0f32c8678eabd48d49d204ba95))
* **plan:** refuse completeness evidence that predates a child status change (bd-ib-0pf5) ([8315cd1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8315cd1847c55bcfbbc13af622aeaf8d1ea68380))
* **plan:** report a stale completeness review and name what changed (bd-ib-0pf5) ([22b997b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/22b997ba8fd27a5c462d5b82253aed4057dadb22))

## [0.179.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.178.0...v0.179.0) (2026-10-09)


### Features

* **dev-tooling:** refuse a Fabro engine call outside the port family ([e164175](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e164175afddc021309f652146bd39e1ec0b952db))
* **dispatcher:** carry the candidate's run wall time into the cost audit record ([fdb47f5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fdb47f516ef516eb507a692f3229c88691758be8))
* **dispatcher:** route every Fabro call through the FabroPort facade ([7353a51](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7353a51820c024c043b345378297a2e931b14c89))
* **fabro-port:** parse the candidate's event stream as an events payload ([ba0a463](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ba0a46376baab7336f7f9aad0e552abfc9a7bac0))
* **fabro-port:** read the needs-human marker from the Petri failure detail ([3383c02](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3383c02f01486067fdd17687bb03342ec25df044))


### Bug Fixes

* **fabro-port:** classify a Petri failure from its detail category and message ([ac0e219](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac0e219821e65747eff7f399df98fb5bdddfe428))
* **watchdog:** accept the Petri recorded_at field as a liveness timestamp ([7c9d661](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7c9d661ec7e34dc61517297ddccfba7f3b0eb670))


### Refactoring

* **fabro-port:** split the permanent-failure classification out of records ([abfd488](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/abfd4882360eab40a0296f765cde575fb6add201))

## [0.178.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.177.0...v0.178.0) (2026-10-09)


### Features

* **dispatcher:** disable harness auto-backgrounding in the sandbox env ([3376699](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3376699e33ea9dcd59de025655b0af8ed9716bfa))
* **dispatcher:** raise the sandbox harness shell-call timeouts ([d33156e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d33156e317033ab415b1ba12123166b28c6ebc1a))

## [0.177.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.176.0...v0.177.0) (2026-10-09)


### Features

* **dispatcher:** render literal ACP commands into the payload graph ([aabe4d9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aabe4d936d60326b90558e99b7779e64ee020264))


### Bug Fixes

* **plan:** compute the archive's own identity instead of a constant actor ([0dee446](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0dee4469fcb89eeea06a6202016aa9a12d215d20))
* **plan:** compute the commissioned reviewer's identity from its own session ([0c14d43](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0c14d43ffeaa330e732eddd1a3206f99103ebfce))
* **plan:** refuse a self-reviewed archive, naming the identity and evidence ([e5911f1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e5911f19fb97530f98cccd63e1024fa5eadf9ad1))


### Refactoring

* **dispatcher:** compose adapter rendering with the resume entry node ([5ee2f99](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5ee2f99f3467ea3f8b4db7751dfad759ee3ca894))

## [0.176.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.175.0...v0.176.0) (2026-10-09)


### Features

* **dispatcher:** enter a resumed run at its unfinished stage on the published head ([5269dc5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5269dc52eb35c0ff78da2b2da8e58afc4e2b7ba7))
* **dispatcher:** gather everything one resume measures before it is graded ([733f915](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/733f915ba5012e64bfe61a3960290d9fcef333ae))
* **dispatcher:** keep the resume and the publish-branch reclaim exclusive ([a414965](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a41496527823aa7aee06c9a80db179f12043d48c))
* **dispatcher:** name the resumed run beside the record's own in the pointer ([9b5975e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9b5975e04d05a4ddfa6b0bd2b9c25ef2aff574a9))
* **dispatcher:** read a publish branch's pull request for a resume ([0829555](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/08295559b3721e105924beb95f72e7bbd7d06012))
* **dispatcher:** refuse a resume naming every applicable mismatch ([73be35f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/73be35fa21262cb2d8b37cf50a245f482210c792))
* **dispatcher:** refuse a resume whose forge read never happened ([3432fca](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3432fcaf12d0248f74078ada7cf84d7be2cfbc98))
* **dispatcher:** resume a published pull request through a dispatcher command ([e770640](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e770640634e810fc00169717350cdc94969effe8))
* **dispatcher:** resume a terminated run from its published pull request ([6e036cf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6e036cff85df07d06bf493c457e26276c7bc737a))


### Refactoring

* **dispatcher:** move every non-dispatch flag declaration out of the router ([c5edb68](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c5edb681e9714d9c97d22a04a62c610e9fd6bfeb))
* **dispatcher:** run one post-verdict tail from both single-dispatch paths ([2b11668](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2b11668b6864e62e501c1327d7dad14972678fc2))

## [0.175.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.174.1...v0.175.0) (2026-10-09)


### Features

* **dispatcher:** drive each factory with its own engine client binary ([2b10cd6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2b10cd61251caa91e41ce852f3018a1aa92032e7))
* **dispatcher:** journal which engine binary drove the dispatch ([c69b331](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c69b33114005cfa8816f26f6d07a901d90ccf54f))
* **dispatcher:** refuse an unusable factory bin before claim, naming whose ([6e13c54](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6e13c54ff3b28414ac21f64cfede7df33dc1201d))
* **dispatcher:** resolve the engine binary per factory ([3515113](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35151136255fa9a084c90807a969daadba2651c6))


### Bug Fixes

* **dispatcher:** keep one factory's engine binary out of another's survey ([7748de7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7748de7c5749f7953e32ff099571132a9a17841b))
* **watchdog:** anchor the quiet window on the last observed progress ([aded477](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aded4775882272d8253de9ae77dd72af0a6c73d9))
* **watchdog:** measure the quiet window from the most recent progress ([0a7b38f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0a7b38fb02fe82a715d0b67106a4efa8d6702892))
* **watchdog:** record the interval that governed a stall cancellation ([ebafdbc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ebafdbc8723afc08378761e592d77c74fa08a888))

## [0.174.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.174.0...v0.174.1) (2026-10-08)


### Bug Fixes

* **proof:** bound a proof record against a declared budget before posting ([3ae814f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ae814fcb0a002630be8fd9e376ff5b16903ea08))
* **proof:** grade an attached proof by fetching and checking its digest ([104a780](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/104a780646c83f1ae12e0fe16e513e0159485471))
* **proof:** pin the under-budget inline record to its pre-change bytes ([9475e29](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9475e29d92c2b83b3496f01115726450f512f042))
* **proof:** travel a bulky proof as a digest-named attachment ([c47f915](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c47f9155152da61a126ff638a8ba96a25dac0931))

## [0.174.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.9...v0.174.0) (2026-10-08)


### Features

* **dispatch:** accept an explicit --workflow path on the operator surfaces ([1beaf31](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1beaf318716e89ae98ac3ba127ec86022280187c))
* **dispatch:** derive the workflow graph's own maximum wall clock ([1df5385](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1df53851873c9f92d559e0afbdecfd3a467941a3))
* **dispatch:** enforce the absolute credential-use deadline in the sandbox ([dc43230](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dc432300115f9fd4b2261bd1ac1c40e8a7bc89de))
* **dispatch:** launch every coding agent behind the credential-use guard ([42775da](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/42775dafdef22604be655c4dbb71e96d7e0656bc))
* **dispatch:** let the operator surfaces name the selection they grade ([702cf66](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/702cf662bc02bdd74123c67e387b743cf5829041))
* **dispatch:** project the absolute credential-use deadline into the sandbox ([8e085d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8e085d528d7f017c7a364e0444c3c5145dc9dd95))
* **dispatch:** size the Codex freshness floor from the resolved workflow ([b575679](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b5756791c032f17e9d7fe5d9f7b638b26725fed1))


### Bug Fixes

* **dispatch:** disarm the credential-use reaper once its group has finished ([33b81a8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/33b81a808e871b5983e8501ae1efa6f8e36406ba))
* **dispatch:** grade the projected credential against the sandbox clock ([8a1bbf4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8a1bbf4e307cfaf104caa688098d012e0757d76f))
* **dispatch:** guard the launches a model_stylesheet makes ACP ([9d8f6ea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9d8f6ea687a7c2b01bcdd8c3adf3c2c5cc685516))
* **dispatch:** keep the classes an earlier node declaration contributed ([1bee6e8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1bee6e8e0bab8139cfb3e50df59759040d5f6261))
* **dispatch:** parse /proc stat after the FINAL comm delimiter ([1a84095](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1a840955f778ddb8b95314beccfe46bbe174b176))

## [0.173.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.8...v0.173.9) (2026-10-08)


### Bug Fixes

* **dispatcher:** honor the current merge hold at the host merge boundary ([7b537ae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7b537ae727a98124f87b4a9d9f49eff81034b587))
* **dispatcher:** refuse a held pull request the host could not disarm ([898d737](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/898d737d577b3ff3018b0f27b61e668e005e18a9))
* **dispatcher:** refuse the host merge when the hold authority is unreadable ([da10486](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da1048622096d5004d0b0272ebf0d4fc09ce38bf))
* **dispatcher:** terminate a newly-held run green at the held boundary ([474b449](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/474b44901e0a5df22c40cf3e74fb44814ce4e935))

## [0.173.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.7...v0.173.8) (2026-10-08)


### Bug Fixes

* **proof:** cite the host record in a host-only Proof of Done pointer ([2016539](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2016539b6a825a5821cb71f2f3d3524bc788fd91))
* **proof:** scope pointer staleness to the record kind the pointer cites ([f95ad6f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f95ad6fd45e6058ad521eabfd8e6b6c7043bf9fe))
* **proof:** wire host containment when no factory run id is attributable ([5ad301b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5ad301b3bb2a7e37197bf610334f03804ec5f338))

## [0.173.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.6...v0.173.7) (2026-10-07)


### Bug Fixes

* **dod-gate:** admit a justified Host-captured assertion and keep its mode ([fe9c4f0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fe9c4f0b1717ecb5c32d83c10a321319d61ed64b))
* **dod-gate:** refuse unsupported modes, missing Reasons and weaker declarations ([38127d7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/38127d71b2593e093afeccdd17bd5ed5d2a2892b))
* **proof-stages:** hold a declared host assertion pending apart from human attestation ([c0c5adf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c0c5adf189ea743d5742f2e56fef450e3162112f))
* **proof-verify:** keep the no-verdict ending to the suite-only shape ([dd3435f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dd3435f5d21f3c0b9c1fb9acf9010732c639f047))
* **review:** require a shown per-assertion factory proof coverage enumeration ([ad4d5c9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad4d5c97b1fdca19f97efdcbd0a949850213d073))

## [0.173.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.5...v0.173.6) (2026-10-06)


### Bug Fixes

* **dispatcher:** make the candidate canary's subject the candidate's own payload ([ac66a47](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac66a471fe79348ea3149be6b27d0f041524842d))
* **launcher:** clean up a provision that is interrupted, not just one that errors ([3db9c63](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3db9c63d6e7554d0cabeb79172dc3c155959bfa1))
* **launcher:** give each invocation its own complete release payload ([5ac4cd2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5ac4cd2ada4ff30595d0c121c13d853e069bf91c))
* **launcher:** grade payload completeness as usable and same-release ([29236b8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/29236b83d3673783e1cce8f9266403e848680695))
* **launcher:** keep the installed build the candidate, and survive the re-exec ([1bd629d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1bd629da6f16c77d7b01fdd89eb41430342ee9f0))
* **launcher:** keep the installed root the candidate with no harness export ([a3882a6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a3882a6ccc0a31965fcaf6593ed3116ea6de32b3))
* **launcher:** keep the inventory step inside refusal and cleanup semantics ([55ec62e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/55ec62ee11636557a0584a9e38a9fe9adbb48bf3))
* **launcher:** pull mkdtemp and checkout identity inside the refusal boundary ([7984f67](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7984f670292a9e017b606b98dba6665cfdf9e72c))
* **launcher:** re-point the candidate when a different source is selected ([66a52bd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/66a52bd1e50386079d53890ed015e9212a727762))
* **launcher:** read the executing release from the retained bytes ([61575cd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/61575cd72cbae9ad2f4d6138442a2b3164ca0343))
* **launcher:** refuse an unusable source payload before claiming work ([a7367f6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a7367f6ddc3ea95d2f7776920397058235db8aa6))
* **launcher:** reject unusable release provenance instead of labelling it ([3fa3b13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3fa3b1314308f7b1efb7939a30d982a692e19360))
* **launcher:** release a payload at completion, after its own consumers ([7a71b6d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7a71b6d645bd0c083ae1bf246567b8b442774503))
* **launcher:** retain a complete payload through plugin-cache eviction ([ea5b4f3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ea5b4f3712ffb45f8179227c952f5428629680da))
* **launcher:** reuse an inherited payload only from the same source ([8a08563](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8a08563ab5fcc81cfd9807e6cdbf29893710be63))
* **launcher:** verify the copy against a pre-copy inventory, not the live source ([edbb15e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/edbb15e3e488bcff91891796e302f0f65a7730a3))

## [0.173.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.4...v0.173.5) (2026-10-06)


### Bug Fixes

* **calibration:** correlate the PR-open diff size in the analysis pass ([cce89d7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cce89d70ec8a85815e3e86a84cc47a5388481e69))
* **calibration:** count assertions with the sanctioned parser at both ends ([2c7068b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c7068bb16de1f0f4ad35f72541ee2ad5b516830))
* **calibration:** record branch-versus-base diff size when a pull request opens ([1c10d21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1c10d21521d2b71ee2ac30b685ef8e5c206c5d86))
* **calibration:** ship the repaired sizing fields to the calibration span ([4d5456f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4d5456f5c959a3443ae26365d574af08f63e544e))
* **dispatch:** name the cap a non-convergence bounce tripped ([2ffe3b6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2ffe3b69c17c73c9a1babada030d7e67c3882d78))

## [0.173.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.3...v0.173.4) (2026-10-06)


### Bug Fixes

* **honeycomb:** build the TDD board through the flexible query-panel API ([d0ce7c7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d0ce7c732b426940e2c8578c8cf4efdd4a2013b6))
* **honeycomb:** reuse persisted board queries instead of re-creating them ([3b3ea3b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b3ea3b4b33d45df9362b6d8781290c6d633e687))
* **honeycomb:** surface the response diagnostic when a Honeycomb call fails ([1108f4e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1108f4e915665d9875e12eb96c57ed2341bf79f2))

## [0.173.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.2...v0.173.3) (2026-10-06)


### Bug Fixes

* **acp:** record the registry snapshot digest the catalog was seeded from ([f4cb3c2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f4cb3c2c0131f674a70e07e2557036d65bd8534d))
* **acp:** seed the registry agent entries from the registry snapshot ([1677f04](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1677f04b020d86595735d458aa5b038830077452))
* **acp:** withhold an agent entry that names no recorded verification run ([90bf3f2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/90bf3f2fbc7b4db1c5a8ca78fae0e5d93ae4998a))

## [0.173.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.1...v0.173.2) (2026-10-06)


### Bug Fixes

* **telemetry:** project the order-guard endpoint into dispatched sandboxes ([f373648](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f373648577e7e52e0974c733759d5e7023e17643))

## [0.173.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.173.0...v0.173.1) (2026-10-06)


### Bug Fixes

* **acp:** refuse a text signature naming only a full HTTP status phrase ([6be48cd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6be48cd473b795ab9d169d81043c6fefbf52cff6))

## [0.173.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.172.0...v0.173.0) (2026-10-06)


### Features

* **dispatch:** grade the drain's renewal before anything is claimed ([e3501f1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e3501f1710cf03cbcbac60a9310c5af704661124))
* **dispatch:** refuse an unrenewable Codex credential before claim ([1c71c4f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1c71c4fc12ad1fe86e9872ae0b95fc4dc1e90c09))
* **dispatch:** refuse before claim through one shared pre-dispatch wall ([2871aad](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2871aad58feb21f0af26394f289350f736f2465e))


### Bug Fixes

* **dispatch:** leave an idle drain's credential unread and ungraded ([8689244](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86892441275c9f7b59b9da444d0e86d2d95259a6))
* **dispatch:** project the host Codex credential without a second renewal ([a36dff3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a36dff32ef9ed25a823ff50179544a775fd3bf8a))
* **dispatch:** refuse an unreadable Codex credential instead of raising ([c4a11ab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c4a11abd220a53bd92c4acce1addb3f03d73c446))
* **dispatch:** report an advance without claiming its cause ([fd2eecf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fd2eecf1eba8f3a63d3bbad72d2ee0d761045fb8))
* **dispatch:** report an advanced-but-insufficient renewal truthfully ([6ec9dab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ec9dabae1af69dfa8cf7c95a514c41fab694176))

## [0.172.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.171.0...v0.172.0) (2026-10-05)


### Features

* **dispatch:** keep the identity state private and report damaged prior state ([f947c54](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f947c5425ab46da34c37944b91b737cb234e7885))
* **dispatch:** opt into persistent Codex credential identity observations ([3865438](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/38654384c025d1db1c90893ad40111a0973f862d))
* **dispatch:** report the session and token identifiers independently ([40dcb0c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/40dcb0c0a1a2c8cf76f3330af398889e4983ee0e))
* **dispatch:** say that identifier continuity is not a validity claim ([b276f65](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b276f659a7774e733983c6318fb8673f4157b870))
* **dispatch:** withhold an unreadable reading so the preceding one survives ([536ea3b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/536ea3b72ea7fbeb6c61e0162c2c904386ddabe6))


### Bug Fixes

* **dispatch:** refuse an observation destination that is the credential itself ([2f8ad75](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2f8ad7595bab26d3545ef98be56db38acb338828))
* **dispatch:** report a non-UTF-8 file as unreadable instead of raising ([4266aaa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4266aaafc21cbb481f5c1f692836ac488bce2178))
* **dispatch:** report an unseen identifier as unknown on a first reading too ([1b6d1a2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1b6d1a2fd5e27dd86e37a4e710a93200a593469c))

## [0.171.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.170.1...v0.171.0) (2026-10-05)


### Features

* **post-host-record:** print the record file's JSON shape in --help ([a8593b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8593b4069dc705ad47e81b3ce98d9c6695b25f7))
* **post-host-record:** state the record file's two unwritten rules in --help ([db12818](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/db12818312d450cd656263ba9bec3dc17e7f97ca))

## [0.170.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.170.0...v0.170.1) (2026-10-05)


### Bug Fixes

* **proof:** grade a verdict beneath a nested heading in the assertion section ([c9cb237](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c9cb237b852999da1998f37f204feb5fa9f8ab88))
* **proof:** keep a verdictless assertion unevidenced beside its siblings ([dda445d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dda445d8b959b106f34b24c27d7b667de0640e5d))
* **proof:** read an authored verdict past the proof output that printed one ([f86ea92](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f86ea9244b655a3edb597cdf4393cdf833c8700d))
* **proof:** resolve the record heading hierarchy generically ([87e6ef8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/87e6ef84ab83e2f05f08ff2f07daa804c6120f8b))

## [0.170.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.169.1...v0.170.0) (2026-10-05)


### Features

* **dispatch:** project the measured proof-asset rendering ([e619798](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e619798077619da776665494736076d3415b2889))


### Refactoring

* **dispatch:** split the dispatch record off the loop module ([d91400d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d91400d6c9b6fece29c1b1c907507612df8c11a1))

## [0.169.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.169.0...v0.169.1) (2026-10-05)


### Bug Fixes

* **dispatch:** reclaim a publish branch through the forge reference interface ([e92ea7f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e92ea7ff9320a4b98397fb09cd85710165a185f6))
* **dispatch:** settle a refused preserve by asking origin what the ref carries ([e4a4a80](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e4a4a8030bcd02a84a62193367503decb78a3db8))

## [0.169.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.168.1...v0.169.0) (2026-10-05)


### Features

* **plan-records:** report a plan epic closed without a verified proof record ([90c990b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/90c990b9314e20950843721a80a35de19ac34f33))
* **plan:** publish every plan Proof of Done record through one primitive ([d5d6a7c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d5d6a7cca66c4da3497fab0d0e4a960cb0b964a6))
* **plan:** refuse an archive whose plan Proof of Done is unverified ([6bcd19a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6bcd19a8f26c8d2c5d9d5023040374dbd2cfcd92))

## [0.168.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.168.0...v0.168.1) (2026-10-05)


### Bug Fixes

* **dispatch:** bound the renewal by killing the whole process tree ([5d63760](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5d63760538a485c5ea09c1b69ba68686c8236b65))
* **dispatch:** condition a login remedy on explicit auth evidence ([f0b1e18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f0b1e1877362ab8480164c5cf9dc91642737859e))
* **dispatch:** derive the Codex refresh guard from the freshness requirement ([9a3bdf1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a3bdf1593b8789b57eb5068e3d8663a5ef7fd3a))
* **dispatch:** renew a dead-zone Codex credential over the ungated RPC ([4325a13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4325a1379fc7c5158a88612350acc39dcf7a770a))
* **dispatch:** spend the ungated renewal RPC from the refresh timer ([35a606a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35a606a3548e189812b0330d06a6bbb3228a281d))

## [0.168.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.167.1...v0.168.0) (2026-10-05)


### Features

* **proof-credentials:** declare a provider management interface per credential (bd-ib-gp2nt5) ([98f92c2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98f92c25b843503961f66b488dc392087c9961f1))
* **proof-credentials:** mint per run where the provider exposes a management interface (bd-ib-gp2nt5) ([53ad653](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/53ad6535b5be15cacc87088b5b87a531e5aeafe7))
* **proof-credentials:** own the dispatch-path selection gate in its own module (bd-ib-gp2nt5) ([2bf4c1a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2bf4c1a99a9f2395f8d6f9a9d9f0413b4db7e14d))
* **proof-credentials:** own the overlay projection in its own module (bd-ib-gp2nt5) ([1bafb07](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1bafb07cb89135949f27cf5c6d4236c4212ac75d))
* **proof-credentials:** revoke the per-run minted credential after the run ends (bd-ib-gp2nt5) ([ee72046](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ee7204651105530790f2c8793b6d4d9b0e7f6462))


### Bug Fixes

* **proof-credentials:** refuse a poisoned goal before the credential is minted (bd-ib-gp2nt5) ([e160b93](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e160b93017634f19847943100fe417198e79be55))

## [0.167.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.167.0...v0.167.1) (2026-10-05)


### Bug Fixes

* **acceptance:** attribute a proof record to any journaled dispatch of the item ([a4ea069](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a4ea0699742a708fa59d6bc0e12239c8218552c0))
* **dispatcher:** hold the publish-branch reclaim while a run of the item is live ([21bf6fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21bf6fbeb62f1a672a9654e3d1b022b1c677eb78))
* **dispatcher:** reclaim a dead run's publish branch, preserving its head first ([c6f9a90](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6f9a90427c08cfbd984c035330ad9e6a0c8e35c))

## [0.167.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.166.0...v0.167.0) (2026-10-05)


### Features

* **acceptance:** close a host-captured item once its independent replay lands ([04bb741](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/04bb7414772ea476511ea978f68868db980d70c8))
* **acceptance:** decide the host leg inside the post-merge proof evidence ([3c38f66](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3c38f66272624372ac1cc3bde7bce8ab7bfeaab4))
* **definition-of-done:** recognise the advisory filing-time findings ([a2e8ccb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a2e8ccb1427c5647a9bec4e19a90a8e6aa130a12))
* **filing-display:** show the parse, modes, capabilities and findings before filing ([013a64b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/013a64b7595c2f6bca2578b9e79880d3e543db9a))
* **host-leg:** judge a host-captured assertion from an independent replay ([f15fd3a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f15fd3a3fd4189f70637396c0948a5f060f3b486))
* **host-record:** compute the publishing identity rather than accept one ([c08f313](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c08f313cf8bd2541c303ea71e31bd91adb7f4d17))
* **host-record:** name the build identity a host record exercised ([5f63485](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f6348571fb8273fd7448cae0f1490d4e39bf6da))
* **host-record:** publish every host record through one posting primitive ([088d949](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/088d94981e03e4cee21d9f93cac4d0f29c5d135f))
* **host-record:** render every proof record through one primitive ([5e6e530](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5e6e53061fb3073ebf56905d00874c11db0e509b))
* **intake:** withhold ready on a mechanical finding and record every finding ([6100801](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/610080149e081fd2b329d3053f1aa6e72a14aed7))
* **needs-attention:** surface each ready item carrying an advisory finding ([e86515a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e86515add6f1c86bc0f80ae78d6e97f5b9be8b39))
* **plan:** author a plan epic's Definition of Done at creation ([a93dfa3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a93dfa34962a8bb49920c8488b7df36e6db190df))
* **plan:** parse a plan epic's Definition of Done with subject=plan ([f14b246](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f14b24602fb4a1aaf2c211c83a21d380680d06be))
* **plan:** refuse a carrier map that leaves a plan assertion unmapped ([22d722e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/22d722eeb22b15f5c426bd7ab3cca463c917c927))
* **plan:** report a missing plan Definition of Done on every resume ([b7acbc6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b7acbc640ecf5aef089810278b8d7e0a852a0b90))
* **pointer:** carry the host_verified record link in the Proof of Done pointer ([77fd6dc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/77fd6dc8bd1f1e9199f58c41c089ed8b747d5a49))


### Refactoring

* **plan:** split the archive leg into its own cohesive module ([dd55e09](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dd55e09b85d25ebb3afd9516c5068f202f6ca6b9))

## [0.166.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.165.1...v0.166.0) (2026-10-04)


### Features

* **accept-valve:** refuse an item whose host leg has not been replayed ([0e35f8f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0e35f8fddb0a3216bdc655b9709ab21769c14cd3))
* **acceptance:** rest a merged item for its pending host-captured leg ([6bb9a89](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6bb9a89c643ba1f7cf757a747b0194754d958ad1))
* **definition-of-done:** parse the host_captured proof mode ([0854625](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0854625a8e82d9b531cc8f113da836a81c933bf5))
* **needs-attention:** surface an item resting for its host-captured leg ([722e227](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/722e227eb421311e0149af5888d6f6481598e681))


### Bug Fixes

* **eligibility:** report the host-captured routing instead of factory-only ([e8becb2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e8becb206b3c058d38e47087fb2bb5cd3f22b4c5))

## [0.165.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.165.0...v0.165.1) (2026-10-04)


### Bug Fixes

* **dispatcher:** declare herdr in dispatcher.sandbox_capabilities (bd-ib-ihlrdr) ([eb4e0fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eb4e0fb9c73865160abb0231b48937cb4aa65d92))

## [0.165.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.164.4...v0.165.0) (2026-10-04)


### Features

* **dispatcher:** accept the committed sandbox-capability mirror ([6ce911d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ce911d10b48cb16cc9d2c8fb87086607fe6f26e))

## [0.164.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.164.3...v0.164.4) (2026-10-04)


### Bug Fixes

* **acceptance:** record a parked acceptance verdict on the item ([3e9c894](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3e9c8945df7f19374f8473cb2f6a6d3b2df5b8dc))
* **acceptance:** report a parked verdict honestly in the dispatch result ([74af8a7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/74af8a708e15a586425721f6f91412fc847cbb8a))
* **acceptance:** surface a verified item in acceptance carrying no pointer ([a1cbefd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a1cbefd9b78a0069f0a6611c05976571b51b8732))

## [0.164.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.164.2...v0.164.3) (2026-10-04)


### Bug Fixes

* **proof:** keep a nested proof fence from merging two assertion sections ([7701cf1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7701cf1a6e6e46fcdb8442fc4bc3ccf7b775b127))
* **proof:** read an assertion's Reproduced line past its fenced proof ([03bbefb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/03bbefb12a0b5903eac9773d7bf82cbdc43b310c))

## [0.164.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.164.1...v0.164.2) (2026-10-04)


### Bug Fixes

* **proof:** admit the not_captured verdict into the proof-record enumeration ([c88ac21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c88ac2173c539db116add968d96d17d0cfb0e199))

## [0.164.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.164.0...v0.164.1) (2026-10-04)


### Bug Fixes

* **dispatcher:** attribute a proof record under either run identifier ([b79053f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b79053f673d21a193f51743d4b23e7417e350774))
* **dispatcher:** reconcile an acceptance-resting item to its missing pointer ([1efb2cf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1efb2cfaa25b95576669e5fd091aa2f180184975))

## [0.164.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.163.1...v0.164.0) (2026-10-04)


### Features

* **cost:** darken a whole run cost rather than report a partial subtotal ([c4e3cd7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c4e3cd79d1663787de4bcfa8fc84b509b108c368))
* **cost:** normalize a model identity by exact match, not a broader prefix ([10e5b1d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/10e5b1d00b20687b29481fe26e62d5d5695cab96))
* **cost:** place each candidate attempt in its own window ([3efbbd6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3efbbd6e0d451dcade23694b437868f9881af9c6))
* **cost:** price the shipped model catalog from one base-rate table ([53a1124](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/53a11240eb9e8ccce15c15505bdcd377676e2805))
* **cost:** resolve an attempt's price catalog-first, candidate table second ([44dc710](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/44dc710e23c144932e65f39504c80c5f43b2cb6d))
* **cost:** route an unobservable chain cost through the existing cost gate ([274d007](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/274d007e5fad5440cd82616becc68549f9e96be6))
* **cost:** sum every candidate attempt into one run cost ([510113a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/510113ac3df2a5243a3911eef57b379669e523e7))

## [0.163.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.163.0...v0.163.1) (2026-10-04)


### Chores

* **factory:** repair proof-to-fix context transport ([4164840](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/416484034dca096dc60680204ea989c48d5948be))

## [0.163.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.162.0...v0.163.0) (2026-10-02)


### Features

* **calibration:** aggregate the guard's order decisions per dispatch (bd-ib-3h5vfq) ([e047cbb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e047cbbd3dedff3ea93149908f8961db10fe0963))
* **calibration:** derive the run's TDD order signals from its commit series (bd-ib-3h5vfq) ([bfaa3ae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bfaa3ae0d5114d66b757c2c684ea3ae74add3e85))
* **calibration:** gather the TDD signals per dispatch at calibration time (bd-ib-3h5vfq) ([f755d5e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f755d5ee2abb6aad95ff41b66796d7c9484f2720))
* **calibration:** label the implement node's adapter for board grouping (bd-ib-3h5vfq) ([d77b452](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d77b4527c3516adae9967086fbdbeef2fbf1571e))
* **calibration:** put the seven TDD order fields on the terminal span (bd-ib-3h5vfq) ([d722f7c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d722f7ca5dfa823d6f9dec365593332a863611af))
* **tdd-order-guard:** key each decision span to its own dispatch (bd-ib-3h5vfq) ([f2c8556](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f2c855660b0d0634b0207e3ef18a4223c7ba4283))

## [0.162.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.161.0...v0.162.0) (2026-10-02)


### Features

* gate a new-grammar ACP chain on the resolved factory capability (bd-ib-jamtsf) ([71526bc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/71526bc40291c042cf9bdfd1d7ba169e42333e3e))
* read the confirmed model and effort off an ACP started event (bd-ib-jamtsf) ([644f5aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/644f5aa946525e3e5426a714854b174693508839))

## [0.161.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.160.0...v0.161.0) (2026-10-01)


### Features

* accept a structured JSON object as an --acp-node value (bd-ib-kc7vzk) ([a8ede58](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8ede5861167cc4fc05a55721dfb4402eb3a11dd))
* carry a protocol candidate's config_options onto the chain primary (bd-ib-kc7vzk) ([ad03833](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad03833ed79cba49c5e0991fb20f088bbef40b10))
* close the two-form candidate grammar and derive identity from the catalogs (bd-ib-kc7vzk) ([a94bbf0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a94bbf076247de0524887097841705d383005486))
* express the workflow's built-in ACP defaults structurally (bd-ib-kc7vzk) ([ae230ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ae230ed04916071d87026b67a80b4e48c067650b))
* gate a config_options chain on the factory capability (bd-ib-kc7vzk) ([ea0d6c6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ea0d6c69294e96c68dad70ecd3af53f641aeb400))
* read per-repository ACP catalog additions under the closed grammar (bd-ib-kc7vzk) ([26ecbd5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/26ecbd5d4c71ddb473c39cd72365cbfbd2b3641d))
* refuse the retired dispatcher.codex_models shorthand (bd-ib-kc7vzk) ([a737e47](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a737e4744cf4944e687ad2470bd777903e9bdd80))
* render a structured ACP candidate into the manual form (bd-ib-kc7vzk) ([8e1f8b5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8e1f8b58016488ebc0e7b3fabda3822cce920b37))
* require model and effort on every codex-acp candidate (bd-ib-kc7vzk) ([43b4618](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/43b4618e45cfe7f1b8399fd6107e056bab1591f8))
* ship the committed ACP agent and model catalogs (bd-ib-kc7vzk) ([c6552bd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6552bde241e6f80ef15b2e2499c9858da16d3f4))

## [0.160.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.159.0...v0.160.0) (2026-10-01)


### Features

* **dispatcher:** journal every declared proof credential by name and how it was provisioned (bd-ib-77vny7) ([18ecb11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/18ecb11d7baf02c9a5115e4fb370e13a2100dae1))
* **dispatcher:** parse dispatcher.proof_credentials and refuse malformed declarations (bd-ib-77vny7) ([58a23b0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/58a23b05a7c37c700bb61d07d8f2716f6bc14783))
* **dispatcher:** refuse a withheld or value-absent proof credential and project the rest (bd-ib-77vny7) ([3594300](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3594300ca0e8ae264168fc3a1dda3879990a4dcc))
* **dispatcher:** wire the proof-credential gate and projection into both dispatch paths (bd-ib-77vny7) ([7874b2e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7874b2e24e96e35ab3e495e7d2c10bf378924c24))

## [0.159.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.158.0...v0.159.0) (2026-10-01)


### Features

* **tdd-order-guard:** admit a new-module stub paired with an uncommitted test (bd-ib-2alvyt) ([167b293](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/167b29300a22752e55fa06060539dbb9b806031e))
* **tdd-order-guard:** arm the guard on every write surface and trace each decision (bd-ib-2alvyt) ([cc6c6fc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cc6c6fc7bf47e4ce77fae945fea41122e8c0af24))
* **tdd-order-guard:** decide a parsed shell write exactly as a structured write (bd-ib-2alvyt) ([9af9a6f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9af9a6fdb10a360cc89a4fa29970c4cb0c5d85b3))
* **tdd-order-guard:** emit a scrubbed OTLP span for every order decision (bd-ib-2alvyt) ([9094363](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9094363fe1eb878ee1cedd1bd49ce58882443650))
* **tdd-order-guard:** join the run trace and no-op without an endpoint (bd-ib-2alvyt) ([254f436](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/254f436bd2b78012b7eed91bcd17f2cdd31f7417))
* **tdd-order-guard:** refuse a product write outside an open Red (bd-ib-2alvyt) ([9b6c04a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9b6c04a4fe7fd5ef745d5f216416e045e4976ba4))

## [0.158.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.157.0...v0.158.0) (2026-10-01)


### Features

* **dispatcher:** grade a factory-captured assertion from the verified record (bd-ib-u6uxjv) ([72ad77d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/72ad77d2c616765f80586487c1122fddb1795b08))
* **dispatcher:** write the Proof of Done pointer after merge (bd-ib-u6uxjv) ([d7c10d8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d7c10d877e172030718aca54d8758cc81e2c4b96))
* **drive:** carry both record links on the pointer when the human leg lands (bd-ib-u6uxjv) ([f6ffbf1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f6ffbf1bf758ae7895385a7e208722e8d3c60ae6))
* **drive:** refuse accept until the human-attested record exists (bd-ib-u6uxjv) ([bc6edf2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bc6edf2b7552a857d898fa153cc850b8befca0f9))
* **needs-attention:** surface the pending human leg and the stale proof pointer (bd-ib-u6uxjv) ([0302d69](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0302d692b070dc2a88c3e38e671fb4a8824240f5))

## [0.157.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.156.0...v0.157.0) (2026-10-01)


### Features

* **factory:** replay the Proof of Done before publication (bd-ib-msnlnv) ([b0a38e5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b0a38e5accbe7dc329c054a217fd712e76ac1f47))

## [0.156.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.155.0...v0.156.0) (2026-10-01)


### Features

* **factory:** create the proof-assets prerelease and journal the measured rendering (bd-ib-b4u6b7) ([fa4a569](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fa4a569dd1536db46dda310ccd81bc3d6046d28f))
* **factory:** publish a draft pull request and capture Proof of Done on it (bd-ib-b4u6b7) ([513a3a1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/513a3a1724f893646797ecdbeafbbad4a6eb806b))
* **factory:** store proof images through one seam under the flat asset name (bd-ib-b4u6b7) ([37d326b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/37d326b7a440a0e8445af2612229d9d35d3a4b56))


### Bug Fixes

* **prompts:** carry the turn-end discipline section in the proof-capture prompt (bd-ib-b4u6b7) ([02bc177](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02bc177fe84b222ac136c9ae5974e7e37df2e171))

## [0.155.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.154.0...v0.155.0) (2026-10-01)


### Features

* **dispatcher:** carry a dod_gate ACP node ahead of implement (bd-ib-s5fj5e) ([2c38e17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c38e17a259f3637511065b17aebf706232f3721))
* **dispatcher:** verify the Definition of Done in the dod_gate prompt (bd-ib-s5fj5e) ([b9043cb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b9043cb844d395e7d5542264a4b7cb38c32275c2))

## [0.154.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.153.0...v0.154.0) (2026-10-01)


### Features

* **next:** exclude an unrunnable ready item from every candidate enumeration (bd-ib-3nq2tn) ([ad46e20](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad46e206fbda7454b885974fb7e2e7133e6af3df))

## [0.153.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.152.1...v0.153.0) (2026-09-30)


### Features

* **dispatcher:** carry a proof mode per Definition of Done assertion (bd-ib-uczggw) ([c47f6e6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c47f6e639e047eae52ce055e06d03b63fb982a0e))
* **dispatcher:** derive the item proof routing and refuse ai-only for a human leg (bd-ib-uczggw) ([72b00aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/72b00aacdd4ddfdb70ce2e990ac77c3727edc8ff))
* **dispatcher:** grade Definition of Done references against the spec tree (bd-ib-uczggw) ([1032c9c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1032c9cd33d77eff2546dbfa094f240706659722))
* **dispatcher:** report definition-of-done: missing on a legacy criteria source (bd-ib-uczggw) ([8d3b0a2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8d3b0a270391c6c1b60b74e2d374834ebf719317))
* **dispatcher:** resolve the Definition of Done section first (bd-ib-uczggw) ([5c40a41](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c40a413599fa1c4b4d595e738d02dfb008ba8a1))
* **dispatcher:** widen the two walls to the Definition of Done section (bd-ib-uczggw) ([e916a3f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e916a3feeb5684c9896c269d0e445125778c3308))
* **needs-attention:** surface an unrunnable ready item as a hygiene fact (bd-ib-uczggw) ([a9279c6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a9279c628dd9190efccaca41549c12b453088fcf))

## [0.152.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.152.0...v0.152.1) (2026-09-30)


### Bug Fixes

* revert unusable manager consumer (bd-ib-zsxwmf) ([6a03db9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6a03db9342131b50a49c689b6f4d0e263de1c5c4))

## [0.152.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.151.1...v0.152.0) (2026-09-30)


### Features

* **dispatcher:** project ACP fallback events into holds, warnings and a fact ([009b15d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/009b15d08038848ee0bb648ea30c666e9ca9084a))

## [0.151.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.151.0...v0.151.1) (2026-09-12)


### Bug Fixes

* consume manager credentials per run (bd-ib-wqhes7) ([8dde3ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8dde3ed8ad6b7c9206877d83a32e7a540b08d0b9))

## [0.151.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.150.0...v0.151.0) (2026-09-12)


### Features

* **dispatcher:** select viable ACP candidate chains before admission (bd-ib-okf3om) ([9390589](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/939058995b2bda0548ea073af972279d15957e68))


### Bug Fixes

* **dispatcher:** gate the reprobe wait on the wave's own verdict (bd-ib-okf3om) ([8472393](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/847239372fa5058e42d653d7d32a4991a0f710a5))

## [0.150.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.149.0...v0.150.0) (2026-09-12)


### Features

* **drive:** add the set-factory-safety valve with a mandatory rationale (bd-ib-jhn2jw) ([4552bd6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4552bd6e7f6e19782ff78da9b3d5bce4de8a3416))


### Refactoring

* **drive:** extract the action-id grammar into its own module (bd-ib-jhn2jw) ([d51e371](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d51e3712d3f6b23a4104ffb4d6369beb12b6929e))

## [0.149.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.148.6...v0.149.0) (2026-09-11)


### Features

* **dispatcher:** exact operator clearance for a typed ACP hold (bd-ib-5ltgny) ([69d401e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/69d401ee74eb2787a347cb326232ec9459cd54c6))
* **dispatcher:** typed ACP availability classifier (bd-ib-5ltgny) ([883d173](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/883d17373569cfb87e61c354f582367813213092))
* **dispatcher:** versioned ACP availability holds and exact clearance (bd-ib-5ltgny) ([e6d88e1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e6d88e1002ebc81e061156d4135d3c7fd94307e1))

## [0.148.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.148.5...v0.148.6) (2026-09-11)


### Bug Fixes

* **workflow:** re-land the verify_pr publish breaker with both fallbacks (bd-ib-b6zc) ([067cd3d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/067cd3da1d50758bcb2905d8986cf81ed0b61661))

## [0.148.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.148.4...v0.148.5) (2026-09-11)


### Bug Fixes

* **factory:** retire vps from active reconciliation inventory ([12ca3cd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/12ca3cd74f38e61c8f3f2e4d7096788dd8508e47))

## [0.148.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.148.3...v0.148.4) (2026-09-10)


### Bug Fixes

* **dispatcher:** add a re-grade arm to reconcile-merged (bd-ib-6hwx) ([0696e98](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0696e981e2ba41e00597fa938aebff6e0835a1dc))

## [0.148.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.148.2...v0.148.3) (2026-09-10)


### Bug Fixes

* **dispatcher:** scope acceptance diff evidence by path (bd-ib-25w53f) ([51d9974](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/51d99744e7552122e6465de72dea2511d7e4352a))

## [0.148.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.148.1...v0.148.2) (2026-09-10)


### Bug Fixes

* **dispatcher:** scope reconciliation by recorded ownership (bd-ib-piir76) ([6f05601](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6f0560132f216b5e901b04c794eba339fe7b8a71))

## [0.148.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.148.0...v0.148.1) (2026-09-10)


### Bug Fixes

* **dispatcher:** enforce operator Git author for Fabro runs ([ba3e6ab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ba3e6aba81f4e0566b309ed333f4c085b16e014f))

## [0.148.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.147.0...v0.148.0) (2026-09-10)


### Features

* **ci:** run the factory-graph gate fail-closed in CI with a pinned upstream fabro (bd-ib-6t4) ([9bc31ec](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9bc31ecaadf02521961e18d67ced6d3d58de2077))
* **dev-tooling:** validate factory graphs through a normalized settings copy (bd-ib-6t4) ([830fd43](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/830fd43edf1d6d6eae1b2bbab16f44427eb97a03))

## [0.147.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.146.2...v0.147.0) (2026-09-10)


### Features

* **dispatcher:** closed ACP candidate schema and chain resolution (bd-ib-qu3htl) ([3805d17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3805d173ad07a47088f32ad5517b03c3a179eef0))

## [0.146.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.146.1...v0.146.2) (2026-09-10)


### Bug Fixes

* **dev-tooling:** gate every factory graph on fabro validate (bd-ib-6t4) ([c162939](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c162939b5c722d528977bfa795012ab067d48e10))

## [0.146.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.146.0...v0.146.1) (2026-09-10)


### Bug Fixes

* **workflow:** restore an implement graph fabro validate accepts (bd-ib-kwat) ([bc71a9e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bc71a9eb07c2c0d349d1c2313d7f9c6e2ffb3002))

## [0.146.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.145.0...v0.146.0) (2026-09-09)


### Features

* **dispatch:** assign a real rank on native ledger adoption (bd-ib-0026) ([a7dc1b9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a7dc1b90f2c492047584f0ac929f40aa2145ecbd))
* **dispatch:** declare factory provenance in every sandbox (bd-ib-dosmpm) ([28ebd8b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/28ebd8becdb14c85a9dce8a6eb5276b848580a89))
* **drive:** add the driver-dispatch:&lt;id&gt; door for host-only items (bd-ib-y4mb) ([8948f55](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8948f55c925808419b5b322b1d70646421f90b6d))


### Bug Fixes

* **workflow:** fail loud when the pr stage publishes no PR (bd-ib-32xd) ([af366d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/af366d59901f50331761c0533d46d918671b798b))

## [0.145.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.144.4...v0.145.0) (2026-09-09)


### Features

* **dispatch:** select the caam-published factory credential slot (bd-ib-4132) ([7ef05af](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7ef05af1928b620ef94fb86d65ae09d31529f9d8))

## [0.144.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.144.3...v0.144.4) (2026-09-09)


### Bug Fixes

* **audit:** derive factory-bypass product prefixes per repo and honor Factory-Override ([c544464](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c544464c1826364a4fce98285ee2741309c9e9db))

## [0.144.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.144.2...v0.144.3) (2026-09-09)


### Bug Fixes

* **dispatcher:** dispatch-stamp write names its cause instead of failing silently ([14d5037](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/14d5037bca8aa1502df0b0de6b2d7312026716e5))

## [0.144.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.144.1...v0.144.2) (2026-09-09)


### Bug Fixes

* **dispatcher:** pr node inherits the workflow Claude default unless a codex_models.pr table is set ([ef06f9a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ef06f9ab97e62b98e9bff703e7f9ffd9ba02e555))

## [0.144.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.144.0...v0.144.1) (2026-09-08)


### Bug Fixes

* **dispatcher:** re-enter the plugin-cache gate at the pr stage boundary ([df75340](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/df7534078287d8979f72c3925c29d5f558046d68))

## [0.144.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.143.0...v0.144.0) (2026-09-08)


### Features

* **dispatcher:** re-probe a rate-limited credential on the loop path ([6c3c30e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6c3c30e962515bae19e1def8490e7d68fac63842))

## [0.143.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.142.2...v0.143.0) (2026-09-08)


### Features

* **needs-attention:** compose the hygiene:idle-factory attention fact ([348f323](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/348f323d81ccbc47aaa1385acf562b23802b7788))

## [0.142.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.142.1...v0.142.2) (2026-09-08)


### Bug Fixes

* **dispatcher:** provision Codex [otel] config so spend telemetry is emitted ([9e2fa2c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9e2fa2c5be36f922286b9ae8b23659c1077b3587))

## [0.142.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.142.0...v0.142.1) (2026-09-07)


### Bug Fixes

* **plan:** the archive sweep skips ratified spec history and gitignored paths ([8affbdc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8affbdcb1b99d50ac6f9832f55cce5362a64ca5e))

## [0.142.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.141.4...v0.142.0) (2026-09-07)


### Features

* **next:** break equal-rank ready ties by ready-age ([232bb1b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/232bb1b546173f9313f02ca61e36697047a1fb75))

## [0.141.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.141.3...v0.141.4) (2026-09-07)


### Bug Fixes

* **deps:** bump livespec-runtime to v0.27.0 and absorb its breaking changes ([5f9b4b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f9b4b479cb47078d89e101cbff02072124a3579))

## [0.141.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.141.2...v0.141.3) (2026-09-07)


### Bug Fixes

* **dispatcher:** gate the sandbox plugin cache and pin one build per run ([1f8642a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1f8642a91041e420a0cd725a29e31fdd7d477b1d))

## [0.141.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.141.1...v0.141.2) (2026-09-07)


### Bug Fixes

* **groom:** file the apply phase's approved cut host-side (bd-ib-nl2tec) ([bde1dbd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bde1dbd6feb457d3875a8d05c4788782fc9d3348))
* **groom:** resolve every blocker handle before filing any slice (bd-ib-cebp3u) ([f6767ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f6767accc81506f0e0b531e8aea0d2557af243c2))

## [0.141.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.141.0...v0.141.1) (2026-09-07)


### Bug Fixes

* **orchestrator-image:** make build-and-verify executable and its wait fail closed (bd-ib-bb41.8) ([dfe50ca](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dfe50caf54bc19f620600a6f397867e6de600feb))

## [0.141.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.140.1...v0.141.0) (2026-09-07)


### Features

* **drive:** refuse an answer press the effective disposition does not admit (bd-ib-3vhgjf) ([5e1ba5b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5e1ba5b312cd1b5bc39d40e34f9df9fd32ecb690))

## [0.140.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.140.0...v0.140.1) (2026-09-07)


### Bug Fixes

* **groom:** read the answer disposition before treating it as consent (bd-ib-it2df2) ([578fdab](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/578fdab58944c3d1ca768e39ac3c9907fd063def))

## [0.140.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.139.0...v0.140.0) (2026-09-07)


### Features

* **dispatcher:** make the pre-dispatch criteria wall variant-aware (bd-ib-5k27yw) ([d20db47](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d20db472288a9ad1d52ef309658058980d6b2fad))

## [0.139.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.138.3...v0.139.0) (2026-09-07)


### Features

* **needs-attention:** surface each attention item's effective answer disposition (bd-ib-br6nmo) ([beee503](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/beee5039a544765b79c68677d6307c47cf3bad62))

## [0.138.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.138.2...v0.138.3) (2026-09-07)


### Bug Fixes

* **dispatcher:** read the needs-human sentinel from output, not script source ([067693d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/067693db609aafcdf8a907476ed80a298892cda8))

## [0.138.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.138.1...v0.138.2) (2026-09-07)


### Bug Fixes

* **dispatcher:** let the groom door's own claim reach the launch leg ([bbb4e3f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bbb4e3f252d545724aeb71ef6c2d2bea1046d805))

## [0.138.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.138.0...v0.138.1) (2026-09-07)


### Bug Fixes

* **bootstrap:** forward LIVESPEC_PLAN_UNATTENDED through the credential re-exec ([a8e3dc4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8e3dc4cd22efe16d98409415c894f526f9b006b))

## [0.138.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.137.0...v0.138.0) (2026-09-07)


### Features

* **groom:** register a two-phase groom workflow variant under .fabro/workflows/ ([e740ab2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e740ab2591a6918801738171ed1bac20c0b7a04b))


### Bug Fixes

* **otel-receiver:** allowlist the sccache and registry cache attributes ([f183676](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f183676789171448e69a6f769f2e5ebe480f9597))

## [0.137.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.136.0...v0.137.0) (2026-09-06)


### Features

* **merge-hold:** render and honor merge_hold across the workflow, both seams, and three input families ([080eded](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/080eded670bd47a1e33141c0d84b8e5c10fe91c0))


### Bug Fixes

* **dispatcher:** a merge-held run terminates green at the pr stage ([a066168](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a066168ef6c32e8600e1e8f0aa35433ddc6c2317))
* **dispatcher:** pair loop-selection import cleanup with module surface test ([638667d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/638667dd4499535704a6212f2356be2093ff2c90))

## [0.136.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.135.0...v0.136.0) (2026-09-06)


### Features

* **groom:** open the groom door from backlog to active under a claim and a pin ([c017389](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c017389aa147f4d91ac7ab524ecc10a3cfd6d4ce))
* **groom:** read a workflow variant's kind from its own run config ([aa104a9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aa104a96dda79c13bc0156e5ca1c6be2e0002954))
* **groom:** record a groom run's draft on the ledger when it needs a human ([8cd9d51](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8cd9d51354e2520ca1c68d06502c7df665af9472))
* **groom:** refuse an apply dispatch that does not resolve to a groom variant ([f318aa4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f318aa4f35ca5940fc4e47fdb7f88da26fdfebe6))

## [0.135.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.134.0...v0.135.0) (2026-09-06)


### Features

* **needs-attention:** the held-item lifecycle — reclaimed, unreconciled, discriminated, and surfaced once ([3d794a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d794a540d7fe3ce4e906e0df138853f4c756dbf))

## [0.134.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.133.2...v0.134.0) (2026-09-06)


### Features

* **drive:** add the set-merge-hold valve, its forge arm/disarm, and a merge_hold projection field ([f8bcfd1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f8bcfd117d40487fa671604b91d39bf8779711df))
* parse the two v100 groom-cut policy settings as inert configuration ([0fb0a0f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0fb0a0f2f925e16861babddfeb85cb178e9be197))


### Bug Fixes

* **groom:** gate approved-slice filing on a recorded approval (bd-ib-ouoq) ([1064ffe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1064ffe5a7a836b6cadc66d1f480f762dfcf610f))

## [0.133.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.133.1...v0.133.2) (2026-09-06)


### Bug Fixes

* **otel:** bind the OTLP receiver on the tailnet for a remote-factory dispatch ([c7710ae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c7710ae3fa62d182b01f247e00d04e19d2003a57))

## [0.133.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.133.0...v0.133.1) (2026-09-06)


### Bug Fixes

* **plan:** refuse a plan archive while code outside plan/ reads it by path ([bdc37b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bdc37b1ee6237b849042d3322bf080cd8abd8b94))

## [0.133.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.132.0...v0.133.0) (2026-09-06)


### Features

* **dev-tooling:** hold every registered workflow variant to the bundle's seam parity ([43c76e7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/43c76e75f72b8317f5c704b38e54e91814273441))
* **dispatcher:** pin the resolved workflow variant to the work-item ledger ([5f9e3a3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f9e3a3a40fcd3910b53abab12c28e8eda407efd))

## [0.132.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.131.1...v0.132.0) (2026-09-06)


### Features

* **dispatcher:** resolve named workflow variants from a dispatcher.workflows registry ([f0a170b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f0a170b4f8efec6ec74bf6fd68efa7dcbd9d0a25))

## [0.131.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.131.0...v0.131.1) (2026-09-06)


### Bug Fixes

* **dispatcher:** journal a registered-install lag warning when a stale session executes an older plugin build (bd-ib-h3mm) ([54da25d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/54da25d9aeba885cec26f1680136d53a27c8e798))

## [0.131.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.130.1...v0.131.0) (2026-09-06)


### Features

* **drive:** resolve-blocked carries the human answer as a ledger comment so the re-dispatch brief flows it (bd-ib-uuohty) ([f3f7f63](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f3f7f6346e74e00ebf0cb8d5392abfb94cf022db))

## [0.130.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.130.0...v0.130.1) (2026-09-06)


### Bug Fixes

* **dispatcher:** key the heartbeat liveness probe on the dispatch id ([9636a96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9636a969f8e218c48394fdb67c015bb16c03f9d3))
* **plan:** tag a metadata-less epic instead of raising KeyError ([6c9e7dd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6c9e7ddebd332f6d5cbf82e5b9d4f8dbf1cb4f91))

## [0.130.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.129.1...v0.130.0) (2026-09-06)


### Features

* **needs-attention:** carry the needs-human run's own account on the valve ([79192c6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79192c6a9a20d8051e8131fc1709a0b910728003))

## [0.129.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.129.0...v0.129.1) (2026-09-05)


### Bug Fixes

* **dispatcher:** janitor venue provisions the janitor checkout itself (bd-ib-ttmeb2) ([0e74c1f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0e74c1facd4896ffbf97eccbe379140ac5b08e32))

## [0.129.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.128.0...v0.129.0) (2026-09-05)


### Features

* **discuss-work-item:** interactive stand-by skill over the context loader (bd-ib-kr334k) ([e9e4d4c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e9e4d4c598f4e2e78760f4dd75b61c3c6f18d318))

## [0.128.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.127.0...v0.128.0) (2026-09-05)


### Features

* **context:** item-context read primitive and `context --json` (bd-ib-g4lj2w) ([1b221da](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1b221dacfc03e3f5c2f6e1689216b107ea338c0f))

## [0.127.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.126.0...v0.127.0) (2026-09-04)


### Features

* **plan:** one-shot idempotent plan-record migration (bd-ib-bmxumc) ([eea591f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eea591facf56a82793dca5e530a32f30922b02a5))

## [0.126.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.125.0...v0.126.0) (2026-09-04)


### Features

* **plan:** typed next_action metadata is the resume authority (bd-ib-yq2tx6) ([30ff89d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/30ff89d4045bb1f52488f03aa626a42cacddb7c3))

## [0.125.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.124.3...v0.125.0) (2026-09-04)


### Features

* **plan:** write the plan-identity anchor and plan_slug on every epic route (bd-ib-cwhos6) ([3779e93](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3779e93ddcfaa40a34f9dc27b5154d709a404f63))

## [0.124.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.124.2...v0.124.3) (2026-09-04)


### Bug Fixes

* **dispatcher:** substitute the resolved contract's inputs into the overlay's prepare commands (bd-ib-8atx) ([79066c7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79066c796fa1507e3789f959fe9893a8b2750a44))

## [0.124.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.124.1...v0.124.2) (2026-09-02)


### Bug Fixes

* **otel-receiver:** allowlist the factory build-telemetry scheme attributes ([44ca04f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/44ca04f5d8bb755f53b51c19ffbd7ef859f67879))

## [0.124.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.124.0...v0.124.1) (2026-08-31)


### Bug Fixes

* **checks:** the doc-only target parse ignores comments (bd-ib-vblnq2.8) ([acaf0ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/acaf0ed2bd954d7ca95d329dee78dc3ea8f92c9e))

## [0.124.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.123.0...v0.124.0) (2026-08-31)


### Features

* **checks:** guard that the integration gates are wired into CI and the doc-only pre-push path (bd-ib-vblnq2.6) ([4217d29](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4217d291db0dd102770278dec29288e05ff0db9a))

## [0.123.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.122.0...v0.123.0) (2026-08-31)


### Features

* **contract:** retire MEASURED_EXEMPTIONS by converting its six sites (bd-ib-vblnq2.2) ([0eb564d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0eb564d009b544b35993050937c155f186487753))

## [0.122.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.121.0...v0.122.0) (2026-08-31)


### Features

* **payload:** template the implement-work-item payload from the resolved integration contract (bd-ib-b7xpzl) ([39526e5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/39526e5c4840da7f7fabc64b71144f11bf67bb5f))

## [0.121.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.120.0...v0.121.0) (2026-08-31)


### Features

* **dispatcher:** conformance-premise contract fields with a closed mode enumeration ([69bd21a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/69bd21a07d5949c6aee7c835bf358b7cacc2892b))

## [0.120.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.119.0...v0.120.0) (2026-08-30)


### Features

* **dispatcher:** validate the declaration against the build's schema version before dispatch (bd-ib-6nbduv) ([b80532a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b80532a65afd319210a82163f6990fc698fcfebe))

## [0.119.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.118.1...v0.119.0) (2026-08-30)


### Features

* **dispatcher:** retire the stale-run-sweep alias of reconcile-runs (bd-ib-az73w3) ([ba050ea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ba050ea3849ef0a7c184e90c073cc71ae2b0e24e))

## [0.118.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.118.0...v0.118.1) (2026-08-30)


### Bug Fixes

* **dispatcher:** journal a reconcile-runs-pass record from the standalone command (bd-ib-gjfcor) ([dd73e4e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dd73e4ea2dade13e2102e94ef79a1ddb1f0f2a77))

## [0.118.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.117.0...v0.118.0) (2026-08-30)


### Features

* **dispatcher:** resolve the integration contract once at plan build and project it to every seam (bd-ib-t5ierm) ([d9c53a3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d9c53a3e8f015f3ada874f668549a1d17177d706))

## [0.117.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.116.0...v0.117.0) (2026-08-30)


### Features

* **dev-tooling:** check-no-fleet-toolchain-literals gate over the dispatcher package (bd-ib-u2d62p) ([095217d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/095217db4992ab87783fe32d7f9b0fe7eb9e33a8))

## [0.116.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.115.0...v0.116.0) (2026-08-30)


### Features

* bound the slot hold for a parked run whose work-item is still live ([93dc544](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/93dc544b9a89eb3d8317efb8b8775724f28f1437))

## [0.115.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.114.0...v0.115.0) (2026-08-30)


### Features

* **dispatcher:** retire the eight per-key resolver modules onto the generic integration-contract resolver (bd-ib-oahwsi) ([a85a944](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a85a944bb105c52405a877487f22e6ca4c5a5633))
* **dispatcher:** typed RepoIntegrationContract schema and generic Declared|FleetDefault|Defective resolver (bd-ib-oahwsi) ([741b102](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/741b102d7db6c6d2fba53b97a33dc035f59a0e06))

## [0.114.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.113.0...v0.114.0) (2026-08-30)


### Features

* **dispatcher:** reconcile every factory automatically on the dispatch path ([6d6e32e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6d6e32e2c6d6c3256fdbcdaa2b25342abfb77794))
* **dispatcher:** route the reconciler's orphan join through RunAttribution ([09027d4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09027d4b99966456738bba04ffce30ccde3ad134))
* **needs-attention:** surface orphaned factory runs from the reconciler's dry run ([5203641](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5203641909f61c23f3234d2954f74f143849adb6))

## [0.113.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.112.1...v0.113.0) (2026-08-30)


### Features

* **dispatcher:** couple lifecycle writes to run reconciliation and add the orphaned-factory-run invariant (bd-ib-nby2xp) ([c5405e5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c5405e53418dfc76ed43d7b209c9a796e81c73f3))

## [0.112.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.112.0...v0.112.1) (2026-08-30)


### Bug Fixes

* **reconcile:** reach the real Fabro server over its own API (bd-ib-gzoayo) ([91053da](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/91053daf4bdacee15a5149b25cd10820d9cb6867))

## [0.112.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.111.0...v0.112.0) (2026-08-30)


### Features

* **workflow:** retire the in-loop human gate — needs-human terminates at a needs_human node and routes to the ledger (bd-ib-dgu3qg) ([b4e140b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4e140b45ced7d3e6c71a0a2fe152c14400aeafb))

## [0.111.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.110.0...v0.111.0) (2026-08-30)


### Features

* **dispatcher:** reconcile-runs over every factory's run inventory (bd-ib-iqyekp) ([60e15bc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/60e15bc7f6f125927cbd6e69b9d27bde4bf4a568))

## [0.110.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.109.0...v0.110.0) (2026-08-30)


### Features

* **dispatcher:** shared run-to-item attribution helper (bd-ib-qvy7sv) ([35ecad1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35ecad162d21e17836daaa54cada25789109a3af))
* **dispatcher:** stamp the Fabro run id and factory onto the work-item (bd-ib-qvy7sv) ([fc535ee](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fc535eec978b23e2ce8a4c9bf262ce4d9a53485c))


### Bug Fixes

* **dispatcher:** name the resolved factory in every blocked-run recovery command (bd-ib-qvy7sv) ([dd3d8a3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dd3d8a35f420f36d48807b6c14ea0936ab8aa14c))

## [0.109.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.108.0...v0.109.0) (2026-08-30)


### Features

* **dispatcher:** operator clearance for a provider-exhaustion record (bd-ib-yhbsd4.4) ([e3d1f15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e3d1f150f8c4f84f475e8f6371bd5d754ff6ad3a))

## [0.108.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.107.0...v0.108.0) (2026-08-30)


### Features

* **dispatcher:** declared janitor-core provisioning (bd-ib-qx4wmo) ([f246498](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f246498c93aa8913d73943450231ca78bc330f6a))

## [0.107.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.106.0...v0.107.0) (2026-08-30)


### Features

* **telemetry:** surface stall-watchdog cancellations as OTLP spans (bd-ib-o3cpko) ([ab930a4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ab930a41c1500105b2b683ee5f2e318801a0c0ad))

## [0.106.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.105.0...v0.106.0) (2026-08-30)


### Features

* **watchdog:** journal a per-poll run-discovery record (bd-ib-n6cobe) ([e0abdaf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e0abdaf7be17f9c66bd2619c83a40d99714fd53c))

## [0.105.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.104.0...v0.105.0) (2026-08-30)


### Features

* **needs-attention:** name the empty-diff leg on a zero-change acceptance park (bd-ib-fkpkmv) ([1d2b6e7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1d2b6e7f493d7c4a7bafb0858e8241afe3f7e9f9))

## [0.104.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.103.0...v0.104.0) (2026-08-30)


### Features

* resolve the default branch in the factory workflow-drift guard ([afd86c2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/afd86c214d08a51f6c7a592f2876a073b0017d4d))


### Bug Fixes

* restore default branch resolver export ([447ee3c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/447ee3cc45e908099b823704e0a5e616d972cc25))

## [0.103.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.102.0...v0.103.0) (2026-08-30)


### Features

* **acceptance:** refuse an empty merged diff for a change-implying item (bd-ib-jzikwb) ([897af44](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/897af44db3b3a9d7d8c36d0c717b372fc31a196e))

## [0.102.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.101.0...v0.102.0) (2026-08-30)


### Features

* **dispatcher:** janitor venue is the merged default-branch tip (bd-ib-f3uuqm) ([9dc92e6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9dc92e65617adf8c94ed4c7b55b0ace89bfb1817))

## [0.101.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.100.0...v0.101.0) (2026-08-30)


### Features

* a file-scoped check matching zero files reports vacuous-match ([d00ae84](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d00ae844177650bb9b1b14951680eae03c6bbd98))

## [0.100.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.99.0...v0.100.0) (2026-08-30)


### Features

* **acceptance:** classify gradeable criteria change-implying by default (bd-ib-e3lr6p) ([5344115](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5344115214fb9721510a750e8da35122efd30a71))

## [0.99.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.98.1...v0.99.0) (2026-08-30)


### Features

* **dispatcher:** resolve the post-merge janitor check-suite from a committed declaration ([a6ebaaf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a6ebaafba2c17f3b169de7085509525ea0faa4d7))

## [0.98.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.98.0...v0.98.1) (2026-08-30)


### Bug Fixes

* **beads112-rehearsal:** secret scan must see the leaked VALUE, not only the variable name ([cb9662b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cb9662b0afe41fcfac9a4d727361b0388c66d0f3))

## [0.98.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.97.2...v0.98.0) (2026-08-29)


### Features

* surface dispatcher-currency staleness as a non-blocking fact ([32ece3f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/32ece3f3fc18813e02b50e810615c2e6ee186e9c))

## [0.97.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.97.1...v0.97.2) (2026-08-29)


### Bug Fixes

* re-base dispatch-admission currency gate onto a deliberate release floor ([9db824f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9db824fd09f827df270f1664c6a8fd5c97de0aee))

## [0.97.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.97.0...v0.97.1) (2026-08-29)


### Bug Fixes

* remove the never-emitted updated_at watchdog liveness fallback ([f1b6144](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f1b6144e31160f72693eb6735ffaf88d35278cec))

## [0.97.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.96.1...v0.97.0) (2026-08-29)


### Features

* cover fabro preflight port contract ([031cef0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/031cef084853347dfa191b26592074b2126a08af))


### Bug Fixes

* align tier-1 EUTs with measured fabro 0.254 run semantics ([a50bdb7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a50bdb730b1c4457d448d524aa2d7207a313f8fc))
* track per-node acp.command adapters in tier-0 EUT ([bd624cc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd624ccbe2c16261135e8209cee4350ce83d9874))

## [0.96.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.96.0...v0.96.1) (2026-08-29)


### Bug Fixes

* **acceptance:** narrow the telemetry arm to genuine verification assertions ([4b1f376](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4b1f37638bf1e6edff776001d427534f489a2354))

## [0.96.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.95.3...v0.96.0) (2026-08-29)


### Features

* **dispatcher:** resolve the janitor-bootstrap recipe the repository declares ([08a5482](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/08a5482b6200aa935b4a29a514cded524f82e342))


### Bug Fixes

* degrade the post-merge janitor on a defective bootstrap recipe ([8c84ffb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8c84ffb783d924e59cd7e75deda99b4e2f4a2760))

## [0.95.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.95.2...v0.95.3) (2026-08-29)


### Bug Fixes

* **dispatcher:** let a reader other than the writer check a preserved pointer for danglingness ([86816e6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86816e6ef9074de8ff3967104d4b43e8baa0fb03))
* **dispatcher:** make a digest-less preserved pointer say why, and print a runnable retrieval command ([7fa5cd7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7fa5cd75174519b0519ac8c95256b40f3aeaa538))
* **dispatcher:** record the PR that carries the item's merge sha ([27e5c28](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/27e5c28c296cab6ba4b4b998c68f959111d34e23))

## [0.95.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.95.1...v0.95.2) (2026-08-29)


### Bug Fixes

* **dispatcher:** count wip_cap claims across every checkout of the tenant ([fe10bf3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fe10bf36ccb9f511739061505da50aece2ef8453))

## [0.95.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.95.0...v0.95.1) (2026-08-29)


### Bug Fixes

* **dispatcher:** derive the exhaustion record's provider from the observed failure ([4385cb8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4385cb8a1c423371d2dac02405fe084ef8c6879a))

## [0.95.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.94.2...v0.95.0) (2026-08-28)


### Features

* **dispatcher:** journal a dead-implementer truncation with its governing condition ([61e39f3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/61e39f3f0906c65f22574522de0e84a3acdcb22e))

## [0.94.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.94.1...v0.94.2) (2026-08-28)


### Bug Fixes

* **dispatcher:** split criteria at a sentence-ending initialism ([dcf13d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dcf13d51cada6ce4dc46f6ef8986bdd489f594b5))

## [0.94.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.94.0...v0.94.1) (2026-08-28)


### Bug Fixes

* **store:** clear blocked_reason on every exit from blocked ([9fba720](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9fba720264824b369219db82dbfe73fddccd5fbc))

## [0.94.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.93.0...v0.94.0) (2026-08-28)


### Features

* **detection:** record detection coverage and surface staleness ([a1a69b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a1a69b1f3e6cbfb947b022b9a3c8594d09b0e604))

## [0.93.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.92.0...v0.93.0) (2026-08-28)


### Features

* **dispatcher:** execute the rework-pending re-dispatch ([7ccf6f6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7ccf6f64d6bc8d54f4486c30e3c4c506fcd227eb))

## [0.92.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.91.0...v0.92.0) (2026-08-28)


### Features

* **dispatcher:** stamp and materialize the rework:pending marker ([74a97bf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/74a97bf975d8bf50c9f2402150af6f87d90f3b3d))

## [0.91.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.90.0...v0.91.0) (2026-08-28)


### Features

* **dispatcher:** add the take-never-file loop probe subcommand ([5a01ce8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5a01ce8730c399f67bec6716fdb63964bec138c7))

## [0.90.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.89.0...v0.90.0) (2026-08-28)


### Features

* **dispatcher:** route every criteria gate through one primitive ([32b25ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/32b25ed5c3ffa109c434895792b20289fe1a10d3))

## [0.89.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.88.2...v0.89.0) (2026-08-28)


### Features

* **dispatcher:** close the preflight and post-merge step discipline ([83d26f3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/83d26f3cd6fa161eb77474e90d5353aaafe73fbd))

## [0.88.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.88.1...v0.88.2) (2026-08-28)


### Bug Fixes

* **dispatcher:** fold flush-left wrapped continuations in the acceptance criteria parser ([e4db2e5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e4db2e5ddbc11732c4b34323a27ef88f2910cb46))

## [0.88.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.88.0...v0.88.1) (2026-08-28)


### Bug Fixes

* **dispatcher:** route a failed AI acceptance pass to ready with a named recovery ([03da32d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/03da32d354fd99da9424b40e3878f755badee7df))

## [0.88.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.87.0...v0.88.0) (2026-08-28)


### Features

* **dispatcher:** resolve the declared master-CI pipeline and retire the fail-open cases ([f391378](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f3913780e2be6056724b962f84a1534694300dd7))


### Bug Fixes

* **dispatcher:** refuse a present-but-unusable master-CI declaration ([1da118c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1da118cff6d4eb408a2ee543deb937a4b96b61d1))

## [0.87.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.86.0...v0.87.0) (2026-08-28)


### Features

* **dispatcher:** widen acceptance verdicts to the ratified evidence rule ([b68358b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b68358be0e97b97417dfaa47fcb689cc11734d9b))

## [0.86.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.85.0...v0.86.0) (2026-08-27)


### Features

* **dev-tooling:** guard the overloaded spec id field against presence tests ([2c618e8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c618e8ecaff514af49cc125d81313a1706c042f))


### Bug Fixes

* **dev-tooling:** catch annotated aliases and walrus reads of the spec id field ([84dcdd2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/84dcdd2c2fd16ad04e78f722e825c0c922b71711))

## [0.85.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.84.4...v0.85.0) (2026-08-27)


### Features

* report which adopters have resolved the current release ([6e8ba62](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6e8ba62cadd5b7b631f80df6ac547ce38c23962e))


### Bug Fixes

* key release adoption on this plugin's name, not the governed project's ([86c985a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86c985aa70309e6e7ce57ad473186faf8c928cb8))

## [0.84.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.84.3...v0.84.4) (2026-08-27)


### Bug Fixes

* **dispatcher:** render an engine-escalated run as an escalation, not a gate ([7424e26](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7424e26a0824ccef2ae4d2e5e28cbe188844b67a))

## [0.84.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.84.2...v0.84.3) (2026-08-27)


### Bug Fixes

* **dispatcher:** shell-quote ACP adapter env values so they survive tokenization ([28947b0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/28947b0b00580b29fbfe307b44618c17cad0c3e3))

## [0.84.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.84.1...v0.84.2) (2026-08-27)


### Bug Fixes

* **dispatcher:** stop injecting the plan anchor into the dispatched agent's brief ([02bb61c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/02bb61ca7157c97355c1529b1fd43d79561f7982))

## [0.84.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.84.0...v0.84.1) (2026-08-27)


### Bug Fixes

* **plan:** discriminate the plan anchor marker from a spec commitment ([35712fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/35712fabf35c31bb4039fb8c0fb1fecb3c180c27))

## [0.84.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.83.0...v0.84.0) (2026-08-26)


### Features

* **dispatcher:** stamp journal invoker attribution at the append chokepoint ([d4371ad](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d4371adcc2fc0d8e4682ecf6e1c9f6605f9ace2b))

## [0.83.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.82.0...v0.83.0) (2026-08-26)


### Features

* **needs-attention:** surface envelope validation failures instead of dropping candidates ([cad326d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cad326da20574672b96dc42b87703cb9b8e3a75e))

## [0.82.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.81.0...v0.82.0) (2026-08-26)


### Features

* **dispatcher:** render the Codex ACP adapter at its baked path via CODEX_CONFIG ([1d08013](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1d080136abc8e95afc79adc63c29b0bfaf27e6fb))

## [0.81.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.80.1...v0.81.0) (2026-08-26)


### Features

* **dispatcher:** resolve every ACP node's adapter from three configuration layers ([8cb6023](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8cb6023644737102016f4f2373e7c8b9ceecee35))

## [0.80.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.80.0...v0.80.1) (2026-08-26)


### Bug Fixes

* **dispatcher:** report loop --dry-run picks instead of an empty outcome list ([115b3e4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/115b3e4b6fbc68a6bf9c1a14808a396ce703bf67))

## [0.80.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.79.1...v0.80.0) (2026-08-26)


### Features

* **dispatcher:** make the Codex compaction token limit configurable ([116526a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/116526a6c74ff8d12bb14ff55654bf5bd07e89e3))
* **dispatcher:** resolve every node timeout from configuration ([702d5a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/702d5a596b875ae33bc774b51a5715c153e84fd1))

## [0.79.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.79.0...v0.79.1) (2026-08-26)


### Bug Fixes

* bind explicit implementer tables to Codex ([2149839](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2149839c13c0303d5b0963e4498396cc7ce0d681))

## [0.79.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.78.1...v0.79.0) (2026-08-26)


### Documentation

* **plan:** record the model commission and classify item A as a minor release ([6355423](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6355423f7595c6f98046f91c2cbfedcd29d9b389))

## [0.78.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.78.0...v0.78.1) (2026-08-26)


### Bug Fixes

* switch implementer default adapter ([4db2ec4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4db2ec47c7621ca620928de120d3d67fd401b7ef))

## [0.78.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.77.0...v0.78.0) (2026-08-26)


### Features

* specify ready-work aging attention ([5c87205](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5c87205deea87b66915b4a70dcbfb0837df365cf))


### Bug Fixes

* batch ready-aging watchable run lookup ([097a748](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/097a7485af603c2b1c0f66d7274a79abbb88d104))

## [0.77.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.76.0...v0.77.0) (2026-08-26)


### Features

* declare ready aging threshold config ([541ab9a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/541ab9ad7ef7e933f04673b11765600d0826a64d))

## [0.76.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.75.1...v0.76.0) (2026-08-26)


### Features

* cover complete wait composition ([b33e5d7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b33e5d7c06f9be8726b20fff30977709d9f4eca6))


### Bug Fixes

* guard needs-attention ownership boundary ([cd6c361](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cd6c361f0d9d85046158f46e56facad978b4e359))

## [0.75.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.75.0...v0.75.1) (2026-08-26)


### Bug Fixes

* allow leased publish retry after rebase ([1a30cdc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1a30cdc8e19405f79be41cab674728183351c3c6))

## [0.75.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.74.0...v0.75.0) (2026-08-25)


### Features

* cover capacity needs-attention residue ([9763d7c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9763d7c93db1abc06c5bac60e0144e942488d0e7))


### Bug Fixes

* honor capacity accounting verdict ([4e9082e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4e9082e9daed9f21e87524f9de06cd7e135b2f26))

## [0.74.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.73.0...v0.74.0) (2026-08-25)


### Features

* require durable ready dwell instants ([b104177](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b104177bde21a52b477ef0778e603fcf3941ee7b))

## [0.73.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.10...v0.73.0) (2026-08-25)


### Features

* specify read-only claim accounting projection ([c6ef34d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6ef34dde10e6d27f378e75b5885fd0bfd322e28))

## [0.72.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.9...v0.72.10) (2026-08-25)


### Bug Fixes

* **spec:** ratify the orchestrator-owned attention facts (v079) ([7c54eb3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7c54eb390a4910bfeea3b9ec0c5d60fbd58e1a11))

## [0.72.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.8...v0.72.9) (2026-08-25)


### Bug Fixes

* **spec:** ratify detection coverage records and staleness facts (v078) ([4dcd6ae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4dcd6ae1f27b55eba3f4276ea2e36f2d7965fada))

## [0.72.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.7...v0.72.8) (2026-08-25)


### Bug Fixes

* **spec:** ratify the needs-attention machine envelope (v077) ([3ec5872](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ec587218891a54c253e8e241b7aad50ab613df8))

## [0.72.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.6...v0.72.7) (2026-08-25)


### Bug Fixes

* **spec:** ratify the take-never-file loop probe (v076) ([79191c4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79191c45e4d5810631f3b8e0e2296105075585c1))

## [0.72.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.5...v0.72.6) (2026-08-25)


### Bug Fixes

* **spec:** ratify the owned-restore-item rule for temporary settings (v075) ([ccbedb9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ccbedb97b9351f477b784672969fe021f951439c))

## [0.72.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.4...v0.72.5) (2026-08-25)


### Bug Fixes

* **spec:** ratify the step discipline and preflight persistence (v074) ([aac849d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aac849d51ffd1a72867e97184b68f305662b76a0))

## [0.72.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.3...v0.72.4) (2026-08-25)


### Bug Fixes

* **spec:** ratify journal invoker attribution (v073) ([6def7aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6def7aa0615051727bb263ec137043d6f7394915))

## [0.72.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.2...v0.72.3) (2026-08-25)


### Bug Fixes

* **spec:** ratify the four-verdict evidence rule and criteria walls (v072) ([89e0345](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/89e0345f0f0ac2479210fe718860e06e2a13f847))

## [0.72.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.1...v0.72.2) (2026-08-25)


### Bug Fixes

* **spec:** ratify the executable rework-pending re-dispatch contract (v071) ([e293349](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e293349f5b027706753e4671ea1b570b265a9f92))

## [0.72.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.72.0...v0.72.1) (2026-08-24)


### Bug Fixes

* **spec:** ratify check-path-anchored gap-tied closure (Gate 3) ([c620f51](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c620f51090246fafec22bf9254286760beed8756))

## [0.72.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.8...v0.72.0) (2026-08-24)


### Features

* add check-path-anchored gap-tied closure decision ([637f5d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/637f5d5e11146ad2f347ccbc28fa273c07dfec05))

## [0.71.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.7...v0.71.8) (2026-08-23)


### Bug Fixes

* recognize Codex cost span model metadata ([630503f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/630503fa1efbbd2663935a3e6abc1c291a19b085))

## [0.71.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.6...v0.71.7) (2026-08-23)


### Bug Fixes

* guard acceptance diff provenance ([4c28a92](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4c28a92d3741769d919658bdafa477a97d944dc7))

## [0.71.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.5...v0.71.6) (2026-08-23)


### Bug Fixes

* grade acceptance against pull request diff ([d5849ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d5849edd5389fa5c458823386e38a8c572eae4c5))

## [0.71.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.4...v0.71.5) (2026-08-23)


### Bug Fixes

* harden preserve reference failure paths ([3749739](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/374973930a859a8366817d1ac34061b9ae1e3f6a))

## [0.71.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.3...v0.71.4) (2026-08-23)


### Bug Fixes

* make dead implementer route fail closed ([cd03106](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cd0310650534e67ed7c21b1393fc3e351fa054e5))
* require dead implementer workflow breaker ([e2216db](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2216dbfbff1f6194c778ed7bc186642a7eb52b0))

## [0.71.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.2...v0.71.3) (2026-08-23)


### Bug Fixes

* preserve all fabro patch references ([c279cf8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c279cf81ef0bf743c937d6988f164342bc8fca35))

## [0.71.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.1...v0.71.2) (2026-08-23)


### Bug Fixes

* **config:** stop an unreadable config from silently disabling the pre-push ledger gate ([f605992](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f605992e548909afffc6adf469cbadfefa846357))

## [0.71.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.71.0...v0.71.1) (2026-08-23)


### Bug Fixes

* **config:** stop blaming the connection prefix for a config that will not parse ([c6c4512](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6c4512f45108424959ad2954a4a862a204ca4ea))

## [0.71.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.70.0...v0.71.0) (2026-08-23)


### Features

* preserve failed fabro work by reference ([5a68bfc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5a68bfc28ed14cd7e67315e878a73ac8db5e7f13))

## [0.70.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.69.0...v0.70.0) (2026-08-23)


### Features

* report codex token spend ([f4cf86c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f4cf86c42e7274c893a1573c39ee7a2ee30279e3))

## [0.69.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.68.5...v0.69.0) (2026-08-23)


### Features

* gate dispatch on provider exhaustion ([918c94c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/918c94c06e43b2153f9e53e1844d491cb5bfa1a1))

## [0.68.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.68.4...v0.68.5) (2026-08-22)


### Bug Fixes

* harden ai acceptance matching ([05f02f9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/05f02f9f2ea56875c4397a597dc7e8ddd831563f))
* preserve one-line acceptance criteria ([8cc2d2d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8cc2d2dd4850d820f9be65d2254323c2df72f6a3))
* relax acceptance diff evidence threshold ([73be6d4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/73be6d4d9cbe38399f6404ba939d63f4658048aa))

## [0.68.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.68.3...v0.68.4) (2026-08-22)


### Bug Fixes

* model no-change dispatch closure ([0030a7c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0030a7c01e8c8b8c8d342486211a028dc6e50712))
* reject net-zero dispatch completion ([2e11405](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e114059c9ebe3320e0193238e565a314539bfcb))

## [0.68.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.68.2...v0.68.3) (2026-08-22)


### Bug Fixes

* fail ai acceptance without criteria ([3132ace](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3132aceedee9b1a971eddd2d5e289bd8dd9ba533))

## [0.68.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.68.1...v0.68.2) (2026-08-22)


### Bug Fixes

* surface bd stderr on zero exit ([45f6761](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/45f67615b46f5a410b2895a5d9471a28ed1c3ff8))

## [0.68.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.68.0...v0.68.1) (2026-08-22)


### Bug Fixes

* keep parsed fabro failure on failed outcomes ([36026f9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/36026f97eee381671839bf1d3f7c8b2a5822d818))
* re-inspect when the fabro failure block lands after the terminal inspect ([ac7ebb0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac7ebb0f8e5ddd73aff24e001bd6e40634773c84))
* surface fabro failure and calibration telemetry ([89997f9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/89997f93d91b936b9721ab72391a20a81a0843dd))

## [0.68.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.67.2...v0.68.0) (2026-08-22)


### Features

* flag ledger MiniJinja opener contamination ([2dc9f1c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2dc9f1cd05e6357289801740dcb8d565127dd6eb))

## [0.67.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.67.1...v0.67.2) (2026-08-22)


### Bug Fixes

* release pre-run dispatch claims ([52d826f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/52d826fca841a86b717584a312fda5f6ee886540))

## [0.67.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.67.0...v0.67.1) (2026-08-22)


### Bug Fixes

* parse inventory sql table output ([3b371e4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3b371e430905bbc542e3ccef45d80258d7296780))
* prove inventory capture uses real bd surface ([e982ca5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e982ca5e90bbeeb6c58fecc2889ec6c339aaf36c))

## [0.67.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.66.1...v0.67.0) (2026-08-22)


### Features

* refuse templated dispatcher goals ([c44f13d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c44f13dd3ffc904e1d5b081101dd9c0db6aa24cd))

## [0.66.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.66.0...v0.66.1) (2026-08-22)


### Bug Fixes

* surface cap override on drive deferral ([c279c10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c279c108154162e682db667e5676399e46c45803))

## [0.66.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.65.3...v0.66.0) (2026-08-22)


### Features

* compare Fabro enemy unit test pairs ([b97af6e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b97af6efee28e85664b1f82b74db4b8f0375ca62))


### Bug Fixes

* preserve Fabro EUT identity defaults ([ef6b4c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ef6b4c0fe61850656f7d9e1e9495c082c2ca5abb))

## [0.65.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.65.2...v0.65.3) (2026-08-22)


### Bug Fixes

* request pr write permissions for app tokens ([b6a85cd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b6a85cd8a0c922b126572c0a0d06fa8af10ff4ef))

## [0.65.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.65.1...v0.65.2) (2026-08-22)


### Bug Fixes

* pin shell-aware beads guard matching ([3377f7d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3377f7d4758eb2b204ad2b0751b2c7ea454546eb))
* unwrap tenant command prefixes ([6c77644](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6c77644134e91d79dfee472bee58bbb88810b699))

## [0.65.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.65.0...v0.65.1) (2026-08-22)


### Bug Fixes

* classify provider usage limits as permanent, not transient ([3e81196](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3e81196af27c2d30753545b232737dc26abdae1e))

## [0.65.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.64.2...v0.65.0) (2026-08-22)


### Features

* verify ledger plan handoffs ([c4daa57](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c4daa57cf5fa69a96a302422ba6ac33778b824b1))


### Bug Fixes

* account for capacity deferral holders ([2c2bf82](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2c2bf826fe65ffb862dade08bb9d19a039d40bc0))

## [0.64.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.64.1...v0.64.2) (2026-08-22)


### Bug Fixes

* reclaim green terminal wip slots ([f41f457](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f41f4578778ed44988c80bcfbaf234d07629eda5))

## [0.64.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.64.0...v0.64.1) (2026-08-22)


### Bug Fixes

* classify codex remote compaction failures ([4ab62a9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4ab62a980a158108b5070469b4d7786c4ae91dd3))

## [0.64.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.63.0...v0.64.0) (2026-08-22)


### Features

* pin Codex model tiers for factory ACP nodes ([7ca091d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7ca091d67c6f85a94d6ae28ae13d3c9299db1c10))

## [0.63.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.17...v0.63.0) (2026-08-22)


### Features

* emit dispatch factory telemetry ([370d841](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/370d841ea553f90995c872f643715def8cbde107))

## [0.62.17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.16...v0.62.17) (2026-08-22)


### Bug Fixes

* diagnose capacity-held dispatch slots ([ae20af1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ae20af10ad2b1e37b62560f594bb73b1d991bfc9))

## [0.62.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.15...v0.62.16) (2026-08-22)


### Bug Fixes

* preserve unmodeled work-item metadata ([a2fbb36](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a2fbb36b331f9988f15a17fab3c99651874c29d7))

## [0.62.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.14...v0.62.15) (2026-08-22)


### Bug Fixes

* mark remote run_turn guard unobservable ([e105ea3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e105ea36e3639ccb15cf756ffedf87ebdbe5cc5f))

## [0.62.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.13...v0.62.14) (2026-08-21)


### Bug Fixes

* recover malformed plan archive timestamps ([08f92c7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/08f92c7409c4617c90916e2273cfaecee3718533))

## [0.62.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.12...v0.62.13) (2026-08-21)


### Bug Fixes

* keep plan archive timestamps parseable ([1bd8f6f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1bd8f6fe0c0a26e0e272bace9b610919da191b12))

## [0.62.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.11...v0.62.12) (2026-08-21)


### Bug Fixes

* **plan:** count ID-hierarchy children in the archive disposition gate ([ca83f58](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca83f581203b0d502cc864ea32e3b232eabcaaa9))

## [0.62.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.10...v0.62.11) (2026-08-21)


### Bug Fixes

* allow reconcile-merged recovery from parked statuses ([8bc1f08](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8bc1f08d0e763bbc8e0909424000ee8a4e6c3cd2))

## [0.62.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.9...v0.62.10) (2026-08-21)


### Bug Fixes

* cover malformed plan timeline comments ([1fb58d0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1fb58d033ed7d4a67e4b766ed846ed3f79bce7a1))

## [0.62.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.8...v0.62.9) (2026-08-21)


### Bug Fixes

* avoid list-work-items child fanout ([ba8ac6b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ba8ac6bf4a7ac42427acb97bfdd15122ee052d3e))
* union dotted parents in list projection ([63274f8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/63274f8803620edee94f94fc2612a778cc844ce4))

## [0.62.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.7...v0.62.8) (2026-08-21)


### Bug Fixes

* journal resolved dispatch factory ([dc6319d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dc6319d8b64e96a9960e299da383b2c605227259))

## [0.62.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.6...v0.62.7) (2026-08-21)


### Bug Fixes

* **dispatcher:** stop shipping the gh-refresh payload in one argv slot ([465f177](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/465f1775d2561921ebc51da21012637e24d9d807))

## [0.62.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.5...v0.62.6) (2026-08-21)


### Bug Fixes

* **otel:** backfill correlation by fabro run id ([2a9c03b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2a9c03bf83b374c080841f4bb983509cae029ee6))

## [0.62.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.4...v0.62.5) (2026-08-21)


### Bug Fixes

* project parent labels in work item JSON ([a3b2515](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a3b25154841d1e6c6367d8cbca52dcd755588ba0))

## [0.62.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.3...v0.62.4) (2026-08-21)


### Bug Fixes

* **dispatcher:** make the gh-wrapper bundle root resolvable so its tests are hermetic ([843207c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/843207c1f2dd2bde24fe667a5639773e4dd17365))
* project gh mint helper into sandbox ([1018548](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/101854805aa7dfdb5c33213971b492ac2bbf3e70))

## [0.62.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.2...v0.62.3) (2026-08-21)


### Bug Fixes

* stamp fabro run id from span events ([9afb620](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9afb6205827b9c311f369f7f26141d6114ccffee))

## [0.62.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.1...v0.62.2) (2026-08-20)


### Bug Fixes

* scope heading coverage TODO ownership arming ([7da375d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7da375da02fc016b4ca313310e1eb4dc9ddea369))

## [0.62.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.62.0...v0.62.1) (2026-08-20)


### Bug Fixes

* **intake:** put apply_intake_dor on the IOResult railway ([8a4ee4a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8a4ee4a2efff51c205937a5d8854ef79a1b8a3e5))
* **spec-reader:** put read_specification_history on the IOResult railway ([df316ea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/df316eac3e0f410afeafb246535fbf5944d100de))

## [0.62.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.61.0...v0.62.0) (2026-08-20)


### Features

* **plan:** warn when plan-record authoring runs past a daily threshold ([7da225c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7da225c227f4f326f60de6658175e841367a5164))

## [0.61.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.60.0...v0.61.0) (2026-08-20)


### Features

* **plan:** let a session dispose a plan child with a recorded rationale ([7e732aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7e732aa4ec148c6399829e4c4bef76a0836266fd))

## [0.60.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.11...v0.60.0) (2026-08-20)


### Features

* **plan:** take the single recorded next action on an unattended resume ([8e6e7b5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8e6e7b5b82b3b2ef7a7d8920b27e561615a95fea))

## [0.59.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.10...v0.59.11) (2026-08-20)


### Bug Fixes

* read the list payload fabro inspect actually returns ([c617088](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c617088352e9da8c1b67534a49ea70f8607b0c06))

## [0.59.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.9...v0.59.10) (2026-08-20)


### Bug Fixes

* preserve legacy content during tenant migration ([144e971](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/144e9716de509fc77a3d6c9ccc0d600a76a1ffc5))
* store acceptance criteria in native bead fields ([f27864f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f27864fe1a64a091ce930a99901f809170baa513))

## [0.59.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.8...v0.59.9) (2026-08-20)


### Bug Fixes

* model deferred ledger status ([349def5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/349def5c5bc5ae271f418e7ef969829f2083cc72))

## [0.59.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.7...v0.59.8) (2026-08-20)


### Bug Fixes

* explain bd status open refusals ([e7bc570](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7bc570f6663135a4b5b4ef22d1ce3dc62eea27a))

## [0.59.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.6...v0.59.7) (2026-08-20)


### Bug Fixes

* enforce authoritative bd dependency child surface ([93b6a15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/93b6a158a5c6fd0136e72f0c547ce82ad0b8d33f))
* probe bd show child divergence ([0a1c614](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0a1c614f72cd08fa27aca3c314e67a82c8f96f66))

## [0.59.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.5...v0.59.6) (2026-08-20)


### Bug Fixes

* route fabro callers through port ([5b82627](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5b82627e40ece203e39794a735a5fe8260bb5d55))

## [0.59.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.4...v0.59.5) (2026-08-20)


### Bug Fixes

* document master-red recovery ([834bccf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/834bccffab0f2c02f20a7652d1d20cca6bb5d7e4))

## [0.59.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.3...v0.59.4) (2026-08-20)


### Bug Fixes

* degrade post-merge primary pull failures ([3ae648b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ae648b8f889189ffb57515f4d445f7f865e7045))

## [0.59.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.2...v0.59.3) (2026-08-20)


### Bug Fixes

* **honeycomb:** make the run_turn dead-man window sane and the payload API-valid ([462611c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/462611c04dc00d855979a79e1aa171c0c89a4fe3))

## [0.59.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.1...v0.59.2) (2026-08-19)


### Bug Fixes

* distinguish sibling-status lookup failure causes and kill the omission trap ([5f9a082](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5f9a082216f9b6f3e73d7d2a3114a4db1bb5de86))

## [0.59.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.59.0...v0.59.1) (2026-08-19)


### Bug Fixes

* count tracked plan children ([e83370f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e83370f2517da0cf6a0b2b273a113a7acf922a29))

## [0.59.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.16...v0.59.0) (2026-08-19)


### Features

* add fabro port facade ([a37cae1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a37cae1151b3c3360cd632494c73e1cfbe0e03d5))

## [0.58.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.15...v0.58.16) (2026-08-19)


### Bug Fixes

* instrument otel trace receiver diagnostics ([8344d72](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8344d722ab56406007c8fb514d8b1a8208b09706))

## [0.58.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.14...v0.58.15) (2026-08-19)


### Bug Fixes

* route sandbox otel to owned receiver ([721c581](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/721c5818737e941e18214b0241f49bd045d94dce))

## [0.58.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.13...v0.58.14) (2026-08-19)


### Bug Fixes

* keep sandbox otel service identity ([a08c448](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a08c448f802b75c566d97efb91fad86bb5138253))
* project fabro service name for sandbox otel ([5cf21cb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5cf21cb8427ae455215391c8102771b45ee21bdf))

## [0.58.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.12...v0.58.13) (2026-08-19)


### Bug Fixes

* diagnose run_turn export marker attempts ([9a8fa5c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a8fa5c1f0417f2ac4315423fb6ea1505bb00bc6))

## [0.58.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.11...v0.58.12) (2026-08-19)


### Bug Fixes

* use host-global run_turn export marker ([d4af39f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d4af39f35f044a807f937c6782de77c13482120a))

## [0.58.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.10...v0.58.11) (2026-08-19)


### Bug Fixes

* **audit:** track the renamed fleet factory App login ([00e864f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/00e864fae1a3732838483e4d123bd4137e52c0d1))
* bound run_turn guard to dispatch window ([95d017a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/95d017aa425e609522f4de5cbb04d9b4e4566bad))
* **effects:** move the tenant-verification cache out of the repo to XDG ([21de9c7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21de9c7a4e465cf0285d8c151b9517a9f5471956))
* prevent stale factory retry fallthrough ([4b6e45f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4b6e45f35b2d781c2d63258ea0eb4793c347eaf6))

## [0.58.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.9...v0.58.10) (2026-08-17)


### Bug Fixes

* **effects:** cross-process tenant-verification cache for one-shot CLI processes ([09dc590](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09dc590aa65f80b39bf68bf0f1449a3dbbf9f991))

## [0.58.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.8...v0.58.9) (2026-08-17)


### Bug Fixes

* recompute anchor probe query hash in rehearsal tests ([9a59859](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a598594b1425d5ed18cc7bb15a66751a1390598))

## [0.58.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.7...v0.58.8) (2026-08-17)


### Bug Fixes

* reject pi-incompatible skill frontmatter ([fcf3e86](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fcf3e86d938ceb8655909d372bb9fe91409a1981))

## [0.58.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.6...v0.58.7) (2026-08-17)


### Bug Fixes

* preserve sandbox gh path refresh ([0eb97d3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0eb97d371e4d183fb369eb30b066c5ad7580cce8))

## [0.58.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.5...v0.58.6) (2026-08-17)


### Bug Fixes

* preserve sandbox path for gh refresh ([d70aafa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d70aafa5860c197c359a3092c85894344a099d07))
* refresh sandbox gh tokens ([170fc70](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/170fc70c8c2b22bdc61483b3924fa419ae5acf41))
* refresh sandbox gh wrapper robustly ([6cee8fc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6cee8fcab95362b2f96e5b2c4795a94d443c5678))

## [0.58.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.4...v0.58.5) (2026-08-17)


### Bug Fixes

* recognize plan parent-child edges ([1f62a25](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1f62a25871d1524117b8e85b4134afa30f683c73))

## [0.58.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.3...v0.58.4) (2026-08-17)


### Bug Fixes

* guard fabro run_turn telemetry absence ([edbfca6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/edbfca6f4a121074b47ae4636ad5fb3fd8b95f28))
* guard real fabro run_turn export shape ([b0c6ebb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b0c6ebb66c02f0fe800002f1db3422f4e027419d))

## [0.58.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.2...v0.58.3) (2026-08-17)


### Bug Fixes

* correct plan archive dependency direction ([3f93312](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f9331281ad17a5769f6b4ece63ea821ffb4eac4))

## [0.58.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.1...v0.58.2) (2026-08-17)


### Bug Fixes

* surface fabro failure cause ([e7e9c58](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e7e9c58a78603a5079bcdfe8914fdd93b35a97ce))

## [0.58.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.58.0...v0.58.1) (2026-08-17)


### Bug Fixes

* persist dispatch factory metadata ([1485021](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/148502170719ddc0278f4503ec0ab09c49c44b30))

## [0.58.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.7...v0.58.0) (2026-08-17)


### Features

* **ci:** batch the cheap checks — ~90 matrix jobs become ~11 gating jobs ([55a16c5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/55a16c5b071e71f9c8f4dd321305d8608a1669c2))


### Bug Fixes

* catch raw plan child records ([232392e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/232392ed21a2b27a1f7c3139aa413dfa5b041458))
* memoize bd tenant validation per invoke key ([4238d55](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4238d553fc0de062ec48117f29e8a25376f96973))
* skip closed dispatch factory lookups ([a01bdd8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a01bdd8a3e564fdcaefba6526853238c2cc97911))

## [0.57.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.6...v0.57.7) (2026-08-17)


### Bug Fixes

* **pre-commit:** wire repo-state checks into the doc-only subset ([93d5f5a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/93d5f5af7999673d1626647efe621a188e593751))

## [0.57.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.5...v0.57.6) (2026-08-17)


### Bug Fixes

* **check:** harden the coverage dedup — clean-env producer + consume-once consumer ([23aaf21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/23aaf21b3347e80ba547c9d00e8151019518322c))
* correct rehearsal fixture label identity ([c426a43](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c426a432b75db86dd8369983dadca5627cc921d2))
* **dispatcher:** widen review-gate verdicts to not-reached and blocked ([88f2276](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/88f2276eb99d1231fa224f330d38dad65cf1c5eb))
* **effects:** memoize repo tenant verification between bd invocations ([80bf7d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/80bf7d68ce55e44d4a4526819489f42b72d5dd3f))

## [0.57.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.4...v0.57.5) (2026-08-16)


### Bug Fixes

* surface dispatcher capacity deferrals ([c0985a1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c0985a1fb32fb43166fff9fa28b96bb1be1b6f18))

## [0.57.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.3...v0.57.4) (2026-08-16)


### Bug Fixes

* surface stranded pre-branch dispatches ([0f7945a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0f7945aded14c0e403ae8ee18e87afc5b60e4f3c))

## [0.57.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.2...v0.57.3) (2026-08-16)


### Bug Fixes

* reap orphaned stale fabro runs ([b13f8c0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b13f8c0ec96346e801a408efb46a1220deeeb048))

## [0.57.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.1...v0.57.2) (2026-08-16)


### Bug Fixes

* keep queued fabro runs out of stall watchdog ([721524a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/721524a7196924acffd7f795f2e6ddb673cfd13f))
* reap stale fabro queued runs ([64e38e5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/64e38e5bd1d961c8027f15fe39e1581da1778ec3))
* tolerate item status lookup failures ([e654b1a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e654b1a2fef63c09dd188991e0f02d9994519d4f))

## [0.57.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.57.0...v0.57.1) (2026-08-16)


### Bug Fixes

* distinguish blocked dispatch exits ([0b235c3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0b235c3c93d6a97748e78cf877ec04450197502b))

## [0.57.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.56.5...v0.57.0) (2026-08-16)


### Features

* orchestrate plan archive review evidence ([2a7e910](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2a7e91076ffb4209c3b5fb2791f6dd6c89a19f71))

## [0.56.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.56.4...v0.56.5) (2026-08-16)


### Bug Fixes

* persist review findings context ([1fc97b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1fc97b462c3c43bf506894a34e6edf37bd2c515b))

## [0.56.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.56.3...v0.56.4) (2026-08-16)


### Bug Fixes

* reject unbalanced-brace sibling-clone dispatcher setup scripts ([94956aa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/94956aa7ba09ed50999c43a40880c0f29d7c3631))

## [0.56.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.56.2...v0.56.3) (2026-08-16)


### Bug Fixes

* **dispatcher:** place fabro --server flag after the subcommand, not before ([6de3a8a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6de3a8a191ad457bfc5841a4d553142ee36fab6c))

## [0.56.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.56.1...v0.56.2) (2026-08-16)


### Bug Fixes

* commit shared vps fabro default ([61eb1bc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/61eb1bc7b93291c5e5f36a75367f892355ecdada))
* **dispatcher:** tolerate per-member sibling-clone failures in sandbox prepare ([89fe7ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/89fe7edb77375c00b0bd9833b2d01f871a4cc933))

## [0.56.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.56.0...v0.56.1) (2026-08-15)


### Bug Fixes

* login to dev-token fabro factory ([ccc30b5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ccc30b5587ae129aebacb982c01c4bf2ba8332e3))

## [0.56.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.55.2...v0.56.0) (2026-08-15)


### Features

* gate the pi package surface with check-pi-plugin-structure ([300fb6b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/300fb6b0cc6a2ae62f136773b5a1b8969526810b))

## [0.55.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.55.1...v0.55.2) (2026-08-15)


### Bug Fixes

* gate plan archive on parent children ([eab456b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eab456b0c2c45c458f42c00b6629890b63a0aa54))

## [0.55.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.55.0...v0.55.1) (2026-08-15)


### Bug Fixes

* record dispatch factory on ledger ([b7e9de8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b7e9de84233e317dc350530dc5daba4307f1c0d1))

## [0.55.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.54.0...v0.55.0) (2026-08-15)


### Features

* thread factory selection into fabro dispatch ([ebfc523](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ebfc523c9a563fbd46af9cf6d1a033687d8ce3b7))

## [0.54.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.53.0...v0.54.0) (2026-08-15)


### Features

* resolve fabro factory target ([a0107ef](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a0107ef9bf5348f3bb9e7d93064d39518b2c41cb))

## [0.53.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.52.4...v0.53.0) (2026-08-15)


### Features

* add append_supervisor_handoff computing the reserved author literal ([ccf217f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ccf217f38098a486819d28b57b43c84911ba505c))

## [0.52.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.52.3...v0.52.4) (2026-08-14)


### Bug Fixes

* resolve configured sibling terminal states ([3e4928e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3e4928e795cec6b40361896bbde99051a358d189))

## [0.52.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.52.2...v0.52.3) (2026-08-13)


### Bug Fixes

* **ci:** add MISE_HTTP_RETRIES alongside UV_HTTP_RETRIES ([403f878](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/403f878fa25f9e3094535ad1f627d2028f261f77))

## [0.52.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.52.1...v0.52.2) (2026-08-13)


### Bug Fixes

* rename the residual plan-thread prose in shipped Python ([6e37f95](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6e37f95f83485a0a32d1084647c57763cb976ac0))

## [0.52.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.52.0...v0.52.1) (2026-08-12)


### Bug Fixes

* gather needs-attention plans from ledger ([7a68b4b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7a68b4b7086e6dd34bda9d23fe5e076a369d923f))

## [0.52.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.51.0...v0.52.0) (2026-08-12)


### Features

* rename list surface to list-plans ([eaeb000](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eaeb000881f83a06f29a5ac75fddbc2d11602669))

## [0.51.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.50.2...v0.51.0) (2026-08-11)


### Features

* add plan ledger handoff behavior ([95ff4e5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/95ff4e572ce3bd0708361c6eb077e61923a1f19c))


### Bug Fixes

* gate plan archive on ledger child edges ([6b5d01f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6b5d01f96fab6019f5717023cca712d1e2f80ec6))

## [0.50.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.50.1...v0.50.2) (2026-08-04)


### Bug Fixes

* restore per-file coverage producer ([487a5b0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/487a5b0172574428be2e84a571f601664625e4c5))
* restore standalone per-file coverage recipe ([fb83c5e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fb83c5e74714ca88ed4e4d9f692f06c54223be28))

## [0.50.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.50.0...v0.50.1) (2026-08-03)


### Bug Fixes

* **dispatcher:** an unreadable policy config is not an unconfigured one ([5b4813a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5b4813a31a05a9a57a3b37ac37360bdde03181de))

## [0.50.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.11...v0.50.0) (2026-08-03)


### Features

* publish awaits scope override signal ([c3d41a5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c3d41a53e5e5458617d182d52d705b731abb4786))

## [0.49.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.10...v0.49.11) (2026-08-03)


### Bug Fixes

* **image:** prove guarded Beads lifecycle behavior ([e2f0a1e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2f0a1eacb4527a4015a2280e1176314c1f3fa3b))
* **image:** prove quote-safe guarded Beads lifecycle ([976caf9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/976caf9744b8a6c1159434da8f2102081935f419))

## [0.49.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.9...v0.49.10) (2026-08-03)


### Chores

* **release:** document and publish Codex hook guard ([0e7ff6e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0e7ff6edde996ab7510ad55b63d352a175af9ac2))

## [0.49.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.8...v0.49.9) (2026-08-02)


### Bug Fixes

* require supervised Fabro web console ([b9d30fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b9d30fa267a3777e1094c4781fa63066f0b599a7))

## [0.49.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.7...v0.49.8) (2026-08-02)


### Bug Fixes

* detect release canary without env seam ([74950f2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/74950f298e6b30f703bc882a8a9380ad12285318))

## [0.49.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.6...v0.49.7) (2026-08-02)


### Bug Fixes

* rewire dispatcher self update to releases ([747f641](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/747f641142fb4f63439078da2493b44982683329))

## [0.49.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.5...v0.49.6) (2026-08-02)


### Bug Fixes

* **mint-app-token:** make it safe to ask the command what it does ([b087d54](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b087d54a8ca677c8d82f16ba6819aac8b5bff1c1))

## [0.49.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.4...v0.49.5) (2026-08-01)


### Bug Fixes

* **hooks:** wire codex_yolo_gate for BOTH resolve_owner shapes ([12830ee](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/12830ee59918e1dbd59c4c2c3f8f1245429ab2e5))

## [0.49.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.3...v0.49.4) (2026-07-30)


### Reverts

* remove unqualified v1.1.2 guard harness ([67ce30c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/67ce30c9f4b2bb18a045e8cb03dd7be45f1861c2))

## [0.49.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.2...v0.49.3) (2026-07-30)


### Bug Fixes

* retire host dispatch cap ([0eeca13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0eeca13123282ea360fa4ef21c31edcee0d399d4))

## [0.49.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.1...v0.49.2) (2026-07-30)


### Bug Fixes

* make Codex ACP full access explicit ([d53080b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d53080b2128668947c18cb506df4e1acb8f9435d))

## [0.49.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.49.0...v0.49.1) (2026-07-30)


### Bug Fixes

* **factory:** raise Fabro checkpoint commit timeout ([be5f7ae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/be5f7ae60cfbd4f87f3cd79877b8f8ba6116cde6))

## [0.49.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.48.2...v0.49.0) (2026-07-30)


### Features

* gate Claude credential usability before dispatch ([37f028c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/37f028c7c50aa1a0a9d1b141d61807a15a4c8306))

## [0.48.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.48.1...v0.48.2) (2026-07-29)


### Bug Fixes

* **hooks:** wire codex_yolo_gate for BOTH parse_manifest shapes before the pin re-lands ([8af024c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8af024cff8ba4e94aad5796884f798f5a3295050))

## [0.48.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.48.0...v0.48.1) (2026-07-29)


### Reverts

* pin livespec-dev-tooling back to v1.0.3 to restore green master ([cf1b7a8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cf1b7a8efc3f308b96158d7ba5af96d0cf3dd405))

## [0.48.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.47.1...v0.48.0) (2026-07-28)


### Features

* add sandbox image override coverage ([168d449](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/168d449317bd2ef6f4c46ac1aa680bab493713ed))

## [0.47.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.47.0...v0.47.1) (2026-07-28)


### Bug Fixes

* honor workflow scope override ([26f2b1b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/26f2b1bd51134b22b2e4c30d718b6de649c8d424))

## [0.47.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.25...v0.47.0) (2026-07-28)


### Features

* add master ci dispatch preflight ([2ae4b2b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2ae4b2be85293bfdc76a390304363bc7cd795b7f))


### Bug Fixes

* journal reject rework valve ([521d7f7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/521d7f71bb50ae5be08eedc627911c6021e3f209))

## [0.46.25](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.24...v0.46.25) (2026-07-27)


### Bug Fixes

* **bd-guard:** allow help on direct mutation commands ([9e652a3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9e652a3476f7446ec6543e4a0f2bae22bb315457))

## [0.46.24](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.23...v0.46.24) (2026-07-27)


### Bug Fixes

* clear assignee on operator moves ([a219f88](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a219f88fa78453ca23c7cf6b5ae59f299c29d72f))

## [0.46.23](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.22...v0.46.23) (2026-07-26)


### Bug Fixes

* provision the worktree pack in the post-merge janitor checkout ([14c3cae](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/14c3cae32c28bc1e7b2cab4d85dde1dfc497e308))

## [0.46.22](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.21...v0.46.22) (2026-07-26)


### Bug Fixes

* reject dead groom priority input ([d3d7cfd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d3d7cfd76d70095585e044c21b50bdc558cb3ab0))

## [0.46.21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.20...v0.46.21) (2026-07-26)


### Bug Fixes

* reclaim dead claims for uncapped admission ([5b32017](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5b32017b9d2d3bbc12b12ceb97374136879c3b0e))
* reclaim dead dispatch claims ([e156b36](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e156b369e59bcdcea6e8ffa322aa7d5a90e8de4c))

## [0.46.20](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.19...v0.46.20) (2026-07-26)


### Bug Fixes

* align needs-attention approve advertisement ([8e46eea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8e46eeaa02115ca3f4bf75a12f437f716f07b168))

## [0.46.19](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.18...v0.46.19) (2026-07-26)


### Bug Fixes

* surface stranded dispatch attention lane ([ebe7419](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ebe7419ee6334fdc7a8a5011512503852ef2cefb))

## [0.46.18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.17...v0.46.18) (2026-07-26)


### Bug Fixes

* refuse bare active moves ([817aeb1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/817aeb1e1c8dc61526c3f5742c822df2ed32fafa))

## [0.46.17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.16...v0.46.17) (2026-07-26)


### Bug Fixes

* resolve reconcile fabro binary ([47c75ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/47c75ac53e1751afba496f7c16e657a019a067d0))

## [0.46.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.15...v0.46.16) (2026-07-26)


### Bug Fixes

* accept zero wip cap in drive config ([3262f60](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3262f60ac589d1a3ddeeefb34cb85c1fc50e0a48))

## [0.46.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.14...v0.46.15) (2026-07-26)


### Bug Fixes

* honor zero wip cap ([a60986e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a60986e2fefcedfb027bef73b250306f25e2348d))

## [0.46.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.13...v0.46.14) (2026-07-26)


### Bug Fixes

* reclaim stale dispatch locks ([acf061c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/acf061cf669c56e5588c3465fc34dae6adc471ef))

## [0.46.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.12...v0.46.13) (2026-07-26)


### Bug Fixes

* harden dispatch lock claims ([a869253](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a869253e79679fb099c5402731b2788bd08c3c80))

## [0.46.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.11...v0.46.12) (2026-07-26)


### Bug Fixes

* **config:** describe the current role-key regime, not the retired fallback ([aab10e3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/aab10e37c5cac777094b85778f844f5109f16dff))

## [0.46.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.10...v0.46.11) (2026-07-24)


### Bug Fixes

* count disposition review rounds ([995b9a3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/995b9a362cda5c802b87e0e993e840806ca05028))

## [0.46.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.9...v0.46.10) (2026-07-24)


### Bug Fixes

* allow unreleased dispatcher plugin builds ([ad715ea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad715ea343704132fb85c3ba615b11e4efc221c3))
* gate stale dispatcher plugin builds ([33bf8d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/33bf8d5dd64986f6429a654614c2b522cdaee9ba))
* staleness gate warns and proceeds when release context is unobservable (bd-ib-n7ce4n deadlock case) ([96ce547](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/96ce547e03c2efe6c9f58d08fdd561731a7e4728))

## [0.46.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.8...v0.46.9) (2026-07-24)


### Bug Fixes

* harden admission mutex pid reuse tests ([3d6a9a8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d6a9a8300781d3852ea090870a36e90d4754894))

## [0.46.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.7...v0.46.8) (2026-07-24)


### Bug Fixes

* classify fabro human input required as blocked ([a8c16fb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8c16fbd504968bdf76b55e36744e79b8f5d0d85))

## [0.46.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.6...v0.46.7) (2026-07-24)


### Bug Fixes

* thread resolved fabro_bin into the admission cap gauge and count all non-terminal non-parked runs (bd-ib-3zek, bd-ib-4cw9) ([edbff85](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/edbff85d571054070ffef5edccfae6d69e2a6238))

## [0.46.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.5...v0.46.6) (2026-07-24)


### Bug Fixes

* refuse origin-unreachable dispatch source ([03c8bf3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/03c8bf35a5e0813ace218c4a16afab85c6acefed))

## [0.46.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.4...v0.46.5) (2026-07-24)


### Bug Fixes

* demote dispatch admission mutex to the host_dispatch_cap counting cap (bd-ib-sd8o deliverable b) ([a84182e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a84182e19f60e8e36b19dd215b229bcb02d690a9))

## [0.46.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.3...v0.46.4) (2026-07-24)


### Bug Fixes

* refresh PR publish base before push ([231e9a4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/231e9a48ecec36096f1312668382d70db00b529a))

## [0.46.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.2...v0.46.3) (2026-07-24)


### Bug Fixes

* add dispatch admission mutex coverage ([f29c968](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f29c9682e936784c69e5628121ae068ad4e03638))

## [0.46.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.1...v0.46.2) (2026-07-24)


### Bug Fixes

* guard factory workflow edits ([3fe97cc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3fe97cc8d02902b15ba489b57c846d15ec96ca69))

## [0.46.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.46.0...v0.46.1) (2026-07-23)


### Bug Fixes

* refuse workflow edits before dispatch ([8eb81fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8eb81fae38a1dc7a4836314b809b1c821ec25312))

## [0.46.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.20...v0.46.0) (2026-07-23)


### Features

* **readiness:** resolve CLOSED cross-repo siblings via sibling_status_lookup (qiqz6b Part B) ([b4e926d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4e926d30bd019ec7390e1ae0e08be83701e656c))

## [0.45.20](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.19...v0.45.20) (2026-07-21)


### Bug Fixes

* **needs-attention:** surface un-triaged backlog work-items ([5804141](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5804141ee00b010ca53aae5c36da6ee99162282d))

## [0.45.19](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.18...v0.45.19) (2026-07-21)


### Bug Fixes

* drop set -euo pipefail from the non-root prepare step (dash, not bash) ([fd98be2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fd98be21cbdc423c9e3a26b19a28c0d7bdd50d89))

## [0.45.18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.17...v0.45.18) (2026-07-20)


### Bug Fixes

* preserve jsonc comments on config writes ([108d390](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/108d3902252643ad84f501cce889adcec71b7a40))

## [0.45.17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.16...v0.45.17) (2026-07-20)


### Bug Fixes

* route the janitor reclaim mutex's own I/O onto the Result track ([0cf21c5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0cf21c536108886e66436edb9dcbadd7fca30c88))

## [0.45.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.15...v0.45.16) (2026-07-20)


### Bug Fixes

* restore the janitor gate for non-root runners and cover the reclaim mutex ([ff97ad8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ff97ad8990758058816757a97f16c747a5b7705a))

## [0.45.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.14...v0.45.15) (2026-07-20)


### Bug Fixes

* derive review cap telemetry from plan ([349fe79](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/349fe79f6bd3b87a8a72cc903c144c3429d4229d))

## [0.45.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.13...v0.45.14) (2026-07-20)


### Bug Fixes

* honor global auto approval in valves ([952d874](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/952d874c5c3c7fe5206efb7aa3925c71f47fc567))

## [0.45.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.12...v0.45.13) (2026-07-20)


### Bug Fixes

* protect janitor stale reclaim race ([ba9fdaf](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ba9fdafef8952ed964ce8236b17a0c84b33f8023))

## [0.45.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.11...v0.45.12) (2026-07-20)


### Bug Fixes

* **fabro:** point review_adapter at the renamed package it already bakes ([a3137d4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a3137d46d677ed985aaabd6d0127db74ee8868cd))

## [0.45.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.10...v0.45.11) (2026-07-20)


### Bug Fixes

* discover the dispatch target's own committed Fabro workflow ([c8bde4a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c8bde4a512c1b6e92f257b08ab25109693af8592))

## [0.45.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.9...v0.45.10) (2026-07-20)


### Bug Fixes

* harden janitor checkout lock ([70cd9df](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/70cd9df8046be09b35392e0a66cd539d3dfea080))

## [0.45.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.8...v0.45.9) (2026-07-19)


### Bug Fixes

* preserve reconcile journal on ambiguous PR ([8e812ba](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8e812ba2f50c491586994f5542a4e0685cd960c9))

## [0.45.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.7...v0.45.8) (2026-07-19)


### Bug Fixes

* load codex yolo gate from plugin hook ([8055848](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8055848d2a7f1047f2392cdf1d3e18f71bc451a2))
* load codex yolo gate from plugin root ([73f5a52](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/73f5a521315bb4d6cc5457dda6c3b90f4023cc2d))

## [0.45.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.6...v0.45.7) (2026-07-19)


### Bug Fixes

* close reconcile merged race ([e957b35](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e957b35c8b002c6c36950bc36542eee519ed8069))

## [0.45.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.5...v0.45.6) (2026-07-19)


### Bug Fixes

* fail closed on codex yolo gate errors ([eeb80fe](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/eeb80febabde1174ff7719adaa3d9bb0d8da2a34))
* fail closed when codex gate load aborts ([8283d5e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8283d5e00abf3daa4d3f7e23df0ee2f4ba834cce))
* force codex refresh full access ([1b87d99](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1b87d99e8a403675dc3baeea4daf06ff66cf3830))
* guard reconcile merged liveness ([cff7225](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cff7225bab5a24a3d3d193baec5543dc8c257434))
* make spec codex handoff EOF-safe ([91b3117](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/91b3117f9be2e3fe509d70790434b4d3971d672f))

## [0.45.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.4...v0.45.5) (2026-07-19)


### Bug Fixes

* add reconcile merged dispatcher red ([3f60465](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f60465919634c17009d8cb824349f4ef794789a))

## [0.45.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.3...v0.45.4) (2026-07-19)


### Bug Fixes

* **ci:** feed jq its large JSON payloads on stdin, not argv ([c6ae317](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6ae317c50e7d465c380ba6985e05951495fafe2))

## [0.45.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.2...v0.45.3) (2026-07-19)


### Bug Fixes

* **dispatcher:** degrade a missing executable to exit 127, not a crash ([74fe125](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/74fe125085aa1e435c29d8462549a7cc872dfca5))

## [0.45.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.1...v0.45.2) (2026-07-19)


### Bug Fixes

* isolate dispatched tmux sockets ([861e40c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/861e40c3505b7ccf66d89b1a394eb1691749a70f))

## [0.45.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.45.0...v0.45.1) (2026-07-19)


### Bug Fixes

* **otel:** allowlist the O4 run_turn span attributes ([4614493](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/461449337b3337d24fa12e71f89b7bbed55ce1d7))

## [0.45.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.44.4...v0.45.0) (2026-07-18)


### Features

* surface host-only attention items ([e1536b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e1536b46d148d4705446544cee00138cb7e8b605))

## [0.44.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.44.3...v0.44.4) (2026-07-18)


### Bug Fixes

* retire factory safety prose fallback ([285321e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/285321e264aa9a304cb50f949e40ef7f922564dc))

## [0.44.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.44.2...v0.44.3) (2026-07-18)


### Bug Fixes

* encode factory safety in beads store ([591fe0c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/591fe0c65f5060add23b81245836a3ae8dadb3f9))

## [0.44.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.44.1...v0.44.2) (2026-07-18)


### Bug Fixes

* **bd-guard:** exclude POST-subcommand tenant/db selectors from create-forcing ([bf0f1b5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bf0f1b54996a41c82340a51c1421e15debb5f003))

## [0.44.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.44.0...v0.44.1) (2026-07-18)


### Bug Fixes

* **bd-guard:** harden create-normalization (2 deploy-blockers + edges) ([be48d54](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/be48d548063440ae11f6526fa2a981ed832ccf0d))

## [0.44.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.43.1...v0.44.0) (2026-07-18)


### Features

* **bd-guard:** normalize bd create to lifecycle backlog (close create drift) ([07bc66f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/07bc66f04109c4e52afa288675a41d70442af43a))

## [0.43.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.43.0...v0.43.1) (2026-07-17)


### Bug Fixes

* route expected failures through effects ([8858c90](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8858c904206cdac400e2556417d2d5dece3686b3))

## [0.43.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.42.0...v0.43.0) (2026-07-17)


### Features

* **drive:** clear-to-inherit for the per-item cap-override verbs ([7b94230](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7b942305e9c575e6558e55bbea07173df8a5b416))

## [0.42.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.41.3...v0.42.0) (2026-07-17)


### Features

* **drive:** per-item cap-override actions and guarded operator move ([b620304](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b620304e3f0b55e26e6e879552367bf80e910824))

## [0.41.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.41.2...v0.41.3) (2026-07-16)


### Bug Fixes

* journal dispatcher auto dispositions ([e579911](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e5799117b6c1b5c99ea0b7545ac58fb659a8017f))

## [0.41.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.41.1...v0.41.2) (2026-07-16)


### Bug Fixes

* preserve dispositions before review telemetry ([3d2ff13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d2ff13189aed9748755cf4e40bba79fdc248c92))

## [0.41.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.41.0...v0.41.1) (2026-07-16)


### Bug Fixes

* add review workflow fallback edge ([3c832d6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3c832d693be74fcabd29cdef205fb9dce72f6c9d))

## [0.41.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.40.0...v0.41.0) (2026-07-16)


### Features

* auto-rework failed AI acceptance ([adfed7e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/adfed7e32a507e2aa1b14bfd4e076d5a5a2f6658))

## [0.40.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.39.0...v0.40.0) (2026-07-16)


### Features

* block review gate at cap ([bdb84d1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bdb84d159f256adbd7a31a851a1bbe9756b5d094))

## [0.39.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.38.0...v0.39.0) (2026-07-16)


### Features

* add real acceptance pass coverage ([1da5747](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1da5747af9ff6d15b1f0e7dedeb162ad0916e5ef))

## [0.38.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.37.0...v0.38.0) (2026-07-16)


### Features

* add drive config surface ([f43a80a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f43a80a2872ca0003974d2c7b873abb77ca1c986))

## [0.37.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.36.0...v0.37.0) (2026-07-16)


### Features

* replace dispatcher mode loop surface ([0cef76a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0cef76a50b43221b67f092d5c844c221e2007771))

## [0.36.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.35.0...v0.36.0) (2026-07-15)


### Features

* add dispatcher needs-human blocked path ([69c3ef6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/69c3ef6881b72b59bedead79a1f62e3ac820b58b))


### Bug Fixes

* surface blocked needs-human resolver ([3ebc82a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ebc82adb43c7603548e97f6d4905138bfe6e464))

## [0.35.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.34.2...v0.35.0) (2026-07-15)


### Features

* add guarded Codex credential refresh ([2206248](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/22062480dc7dd3597be225642d7bac5981cded97))


### Bug Fixes

* fail stale Codex credential refresh ([0a7202d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0a7202d76f2ed77568c1b8c86b590d001b94b464))
* report codex refresh dry-run decision ([069d85c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/069d85c4d6a5efe4ceaef951ed4c3d997de061d9))

## [0.34.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.34.1...v0.34.2) (2026-07-15)


### Bug Fixes

* retire needs-human resolver ([5e8c2d9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5e8c2d9ab5cb0c651c3cc1ff9354cbd4ea4d15c3))

## [0.34.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.34.0...v0.34.1) (2026-07-15)


### Bug Fixes

* cover review gate telemetry failure modes ([fda7106](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fda7106894fd264e8abe38fe834247454d748eb0))

## [0.34.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.33.0...v0.34.0) (2026-07-15)


### Features

* emit review gate telemetry ([29a253b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/29a253bb8329527c000d4822e2e7df4d894579db))

## [0.33.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.32.0...v0.33.0) (2026-07-15)


### Features

* add codex credential status alarm ([cd29e9a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cd29e9affe064ebbe3b23b1ef6e122905cc9fb92))

## [0.32.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.31.0...v0.32.0) (2026-07-15)


### Features

* add dispatcher policy setting coverage ([43b399c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/43b399c7ecb56d7bca1c314a9dfd3917acf35778))

## [0.31.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.30.6...v0.31.0) (2026-07-15)


### Features

* factory-bypass audit — surface merged product-code PRs not authored by the factory GitHub App (work-item bd-ib-c4a2bi) ([68e7ce0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/68e7ce02ffc0b1c0a7085bd52161e3e2e41d929c))

## [0.30.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.30.5...v0.30.6) (2026-07-15)


### Bug Fixes

* **bd-guard:** guard bd ready --claim + bd defer, harden mode-file read ([6df358f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6df358f1c700cfb8431943a9cb654bed02373492))

## [0.30.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.30.4...v0.30.5) (2026-07-14)


### Bug Fixes

* **bd-guard:** close --format bypass, add host-wide mode file, emit span on fail-mode block ([0831120](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0831120bb0b4eb0111a2ecacf9324ed43917e4d3))

## [0.30.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.30.3...v0.30.4) (2026-07-14)


### Bug Fixes

* **dispatcher:** contain the Codex refresh sentinel inside the sandbox ([2e98870](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e9887050e976294d32407418127878d3a8d520e))

## [0.30.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.30.2...v0.30.3) (2026-07-14)


### Bug Fixes

* **ci:** restore mise trust scope inside the wrapper for the greeting assertion ([4ffad84](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4ffad842510afc5e520443a97698deb99f274e51))

## [0.30.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.30.1...v0.30.2) (2026-07-14)


### Bug Fixes

* **ci:** resolve just inside the 1Password wrapper in the golden-master gate ([4876dea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4876dea1f1fa77652deb690efffc5c88db9dc3ef))

## [0.30.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.30.0...v0.30.1) (2026-07-13)


### Bug Fixes

* keep janitor worktrees out of repo root ([103f7c8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/103f7c8a70dc27304bbf94bb3562ce62039e7e12))

## [0.30.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.29.1...v0.30.0) (2026-07-13)


### Features

* **bd-guard:** emit bd.invoke OTLP span per call (default-on, fail-open) ([e30ada0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e30ada0f635e3495344947abf3652d245c4af2a0))

## [0.29.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.29.0...v0.29.1) (2026-07-13)


### Bug Fixes

* consume baked codex-acp global fetch-free (drop [@0](https://github.com/0).16.0 pin) ([9158752](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/915875223999a7a867be7d7f81d21c17b4c033c1))

## [0.29.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.28.1...v0.29.0) (2026-07-13)


### Features

* codex-acp golden-master gate (repository_dispatch + status callback) ([0d0b0c2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0d0b0c234b505880d4ca5907564604f02f7ad9d0))

## [0.28.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.28.0...v0.28.1) (2026-07-13)


### Bug Fixes

* **ledger-gate:** print each written remap on partial heal; project not reload ([4328aa9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4328aa95889762294a70bfb05c207fe3c011fc86))

## [0.28.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.27.0...v0.28.0) (2026-07-13)


### Features

* **ledger-gate:** auto-heal-loud pre-push conformance gate ([86632ad](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/86632adc731e60c094119bae79d664bb98d0de2e))

## [0.27.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.26.0...v0.27.0) (2026-07-13)


### Features

* **bd-guard:** guard bd reopen + harden install.sh fresh-provision relocate ([6635f22](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6635f22e341e77fd91fa5dc5f1af5fe6996e02c9))

## [0.26.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.25.0...v0.26.0) (2026-07-13)


### Features

* bd guard wrapper (warn-first) — reject non-lifecycle status/claim ops ([65b2d68](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/65b2d68cff57d1680156ee71d13a61b5d892c0d3))


### Bug Fixes

* **bd-guard:** repair install/rollback self-recognition; close claim/-- holes ([299dc5e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/299dc5e323536423a5b2cb97371e3ef8af62a532))

## [0.25.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.24.0...v0.25.0) (2026-07-12)


### Features

* pre-push ledger-conformance gate (fail-soft, case-aware heal guidance) ([0fb66ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0fb66ed204a125b62a6a475a9f285503751630c1))

## [0.24.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.23.0...v0.24.0) (2026-07-12)


### Features

* drive the file-tail OTel egress driver (P-factory, livespec-3lev.2) ([5e683e4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5e683e4ec7163ddc8e65b2fefd062e9b1d22919f))


### Bug Fixes

* bind OTLP receiver to the docker bridge gateway (P-factory, livespec-3lev.2) ([fc17518](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fc17518e24ff680fdd60bf152798bb0fe84dfd9c))

## [0.23.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.22.3...v0.23.0) (2026-07-12)


### Features

* standalone ledger-normalize + generalize status normalizer (in_progress→active) ([9ea4f1a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9ea4f1ac97db5b6b2acd1e4658dc29e6f5e8bbc2))

## [0.22.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.22.2...v0.22.3) (2026-07-12)


### Bug Fixes

* reflector file_new sets lifecycle status (backlog) after create ([ea1e441](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ea1e441759365fc817fddf2453609f2314cecd4d))

## [0.22.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.22.1...v0.22.2) (2026-07-12)


### Bug Fixes

* **golden-master:** register custom statuses + seed a ready item ([b13afd1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b13afd1da938e54ad2188f927ad96bb0cf099d9a))

## [0.22.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.22.0...v0.22.1) (2026-07-12)


### Bug Fixes

* split dispatcher run commands ([fb3f078](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fb3f07833fe0b98fdd0e625251c4a47cffd9bf58))

## [0.22.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.21.0...v0.22.0) (2026-07-12)


### Features

* extract dispatcher run commands ([456e40e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/456e40e49bafbe86060871d3d0c787c92790dc82))


### Bug Fixes

* preserve dispatcher mini-hub imports ([9b6c094](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9b6c0946f174ccc6dec1b02b171ba7197190374a))

## [0.21.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.20.1...v0.21.0) (2026-07-12)


### Features

* extract dispatcher run checks ([9344760](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9344760e7f1c3ac180a614b57191005edce88f05))

## [0.20.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.20.0...v0.20.1) (2026-07-12)


### Bug Fixes

* remove dispatcher loop facade ([d78ef03](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d78ef034d303e0ff1a9c55927765f39eb2ffb88f))

## [0.20.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.19.0...v0.20.0) (2026-07-12)


### Features

* extract dispatcher loop primitives ([d161818](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d161818c35abfcb39bbbb34ab2dadc99259703f8))

## [0.19.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.18.0...v0.19.0) (2026-07-12)


### Features

* extract dispatcher otel wiring ([f3ac8b3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f3ac8b38604272ec55a3b168d9a70cd836de8a69))

## [0.18.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.24...v0.18.0) (2026-07-11)


### Features

* extract dispatcher post-verdict reflector ([f2005e1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f2005e158efcd7127b05f131319cc67ea59b9bff))

## [0.17.24](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.23...v0.17.24) (2026-07-11)


### Bug Fixes

* extract dispatcher calibration emit cluster ([8f77084](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8f7708458364c11eec9cb8ea62563bd12072f0ca))
* preserve calibration emit token supplier ([09246fd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09246fd1d7ee3fa6bd9b6a434372faf467bea827))

## [0.17.23](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.22...v0.17.23) (2026-07-11)


### Bug Fixes

* make beads invoke embedded-ledger-aware (skip family-secret + tenant-match guards) ([b65a6b2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b65a6b2a3d921eb8e7be28a8b5aeb57139fc6bbf))

## [0.17.22](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.21...v0.17.22) (2026-07-11)


### Bug Fixes

* extract dispatcher ledger close cluster ([72d8ca8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/72d8ca833b74631bb525e448739d7278c68934d3))

## [0.17.21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.20...v0.17.21) (2026-07-11)


### Bug Fixes

* decompose dispatcher credentials cluster ([9071b6b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9071b6ba0cb5079ba1f4119c8a9fa99119218498))
* split dispatcher codex auth cluster ([bdf4e59](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bdf4e5907e61a13f5cd56036ce00026109dcb266))

## [0.17.20](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.19...v0.17.20) (2026-07-11)


### Bug Fixes

* extract needs-human dispatcher routing ([00a44af](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/00a44affbf2743a1f30a0eb69dabf4635c79e12f))

## [0.17.19](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.18...v0.17.19) (2026-07-11)


### Refactoring

* extract dispatcher completion cluster ([755fbf2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/755fbf244986ba873cca6394c9a9d985b2efe45c))

## [0.17.18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.17...v0.17.18) (2026-07-11)


### Refactoring

* extract dispatcher admission cluster ([bc2ac76](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bc2ac76d683f1977e7c0800afff63cdbee988037))

## [0.17.17](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.16...v0.17.17) (2026-07-11)


### Bug Fixes

* expose dispatcher self-update boundary ([1ad7f01](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1ad7f012ec8a970d3400d2c31500643965832304))

## [0.17.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.15...v0.17.16) (2026-07-11)


### Bug Fixes

* decompose dispatcher planning layer for honest per-file LLOC (bd-ib-9t1) ([61112ef](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/61112ef48f37090de9478a47e39efa38a36c278b))

## [0.17.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.14...v0.17.15) (2026-07-11)


### Bug Fixes

* derive dispatch tenant-secret requirement from beads ledger mode ([cca9372](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cca93727ff16a4a866f065e8a3af192f32f85bc1))

## [0.17.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.13...v0.17.14) (2026-07-11)


### Bug Fixes

* address dispatcher merge review findings ([1b0efc2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1b0efc2521c59b9add5910bf64592b407ba3d2f1))
* decompose dispatcher merge engine ([ba5fa8b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ba5fa8b23cfc7aa7b7d23ad5dc7ac3bfd3480dc5))
* decompose otel receiver parsing ([75a5e82](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/75a5e82e4556d6b7fc41fe4dd2b01249a1186fad))

## [0.17.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.12...v0.17.13) (2026-07-11)


### Bug Fixes

* decompose beads client argv helpers ([471ae04](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/471ae0450d71e12997505939a63af272034b58a2))

## [0.17.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.11...v0.17.12) (2026-07-11)


### Bug Fixes

* extract drive human valve actions ([b06dbc6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b06dbc6097559aed3848b7a71cc4c1e036dc95c0))

## [0.17.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.10...v0.17.11) (2026-07-11)


### Bug Fixes

* extract dispatcher reflection spans ([8be2f30](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8be2f30e0e9bb0e4608f49c37daf9287e1ed3a32))

## [0.17.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.9...v0.17.10) (2026-07-11)


### Bug Fixes

* extract store mutations ([21c836e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21c836e59bf342087e6d78b0fbc68275877aa7b5))

## [0.17.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.8...v0.17.9) (2026-07-11)


### Bug Fixes

* extract needs-attention core roots ([3ba8a83](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ba8a83ba740cc305dca1f4b213e415040540099))
* extract otel enrich tail ingest ([f69a22a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f69a22a448d8af9bfadb2246e043c44c1fc9ed7e))

## [0.17.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.7...v0.17.8) (2026-07-11)


### Bug Fixes

* extract dispatcher cost gate cluster ([abb5d71](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/abb5d715778f024cb12d9c0b3ac53387c6aafee7))

## [0.17.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.6...v0.17.7) (2026-07-11)


### Bug Fixes

* decompose dispatcher cost sink span pricing ([46e8ea0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/46e8ea09077d22a23ad07a660efc75926b83d946))

## [0.17.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.5...v0.17.6) (2026-07-11)


### Bug Fixes

* extract dispatcher fabro launcher io ([ae4120b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ae4120b06cf32d2a8822992efaccfedddbdea96e))

## [0.17.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.4...v0.17.5) (2026-07-11)


### Bug Fixes

* decompose reflector oob helpers ([720be73](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/720be73c8998c98e5f118266fb1ce2092eca5d7c))
* remove reflector private helper facade ([af4a5c2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/af4a5c29af669f0100bbd5c22c6016aa1f68b913))

## [0.17.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.3...v0.17.4) (2026-07-11)


### Refactoring

* decompose dispatcher plan ([16ad6cb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/16ad6cb4272b6d77be642df099c9349328769d87))

## [0.17.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.2...v0.17.3) (2026-07-11)


### Bug Fixes

* extract dispatcher path helpers ([a3a9190](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a3a91906678b5aa502a460f047ae9580bd305862))

## [0.17.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.1...v0.17.2) (2026-07-11)


### Bug Fixes

* deliver the oversized-body 400 cleanly (drain before close) to end the OTEL receiver RST flake ([530776c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/530776c945bdbb87d6007ded830049897a44e3b3))

## [0.17.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.17.0...v0.17.1) (2026-07-11)


### Bug Fixes

* fail open when the autonomous audit journal is unreadable ([98be824](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/98be824817ac7e57ff31346063dbc5956154f305))

## [0.17.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.16.0...v0.17.0) (2026-07-11)


### Features

* add the in-band needs-human resolve-or-escalate stage (bd-ib-82a.4) ([3f5f795](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f5f79578f1154f7c81569656712112ecbb26614))

## [0.16.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.15.0...v0.16.0) (2026-07-11)


### Features

* collapse the two human-delegable valves under armed autonomous mode (bd-ib-82a.3) ([9a1c8ec](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a1c8ec926e7b87c87dbb5c5822264a5d4d29435))

## [0.15.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.14.1...v0.15.0) (2026-07-11)


### Features

* publish the per-decision autonomous audit record + read surface (bd-ib-82a.2) ([ca28c00](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca28c001d84e32a0ed8cc10a36d6123f738117f3))

## [0.14.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.14.0...v0.14.1) (2026-07-10)


### Bug Fixes

* avoid duplicate otel error replies ([50fa105](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/50fa10540649a89969570a98ab2fd4c79fe946ea))
* clear phase-1 structural warnings ([3d395fa](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3d395fa18a6a1feec2a711b77889edc36661bbdf))
* preserve verdict value contracts ([c85147c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c85147c5f92b1c76ca28695e7e7dd4b314047120))

## [0.14.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.16...v0.14.0) (2026-07-10)


### Features

* arm full autonomous mode via two-factor loop opt-in (bd-ib-82a.1) ([580c55b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/580c55b8280494c3ce9496b36dcc9bbcd3aed75a))

## [0.13.16](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.15...v0.13.16) (2026-07-10)


### Bug Fixes

* route cli writes through io seam ([833287f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/833287f0e2226957405adaa937de7bc5ecfdcbd0))

## [0.13.15](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.14...v0.13.15) (2026-07-10)


### Bug Fixes

* bounce human-gate-blocked runs to backlog in the unattended factory ([7d822d8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7d822d84a23484282b118bf8b3d3fc6e4dcdbe22))

## [0.13.14](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.13...v0.13.14) (2026-07-10)


### Dependencies

* bump Fabro sandbox image pin v0.37.2 → v0.37.3 (restore dev-tooling lockstep) ([b6dd408](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b6dd408e77ebaba9c0512d2e81498bdf61cb7b7d))

## [0.13.13](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.12...v0.13.13) (2026-07-10)


### Dependencies

* bump Fabro sandbox image pin v0.37.1 → v0.37.2 (restore dev-tooling lockstep) ([0900e1a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0900e1a91bf4bd728c47e4fe4839a1f0ed66d08d))

## [0.13.12](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.11...v0.13.12) (2026-07-10)


### Bug Fixes

* rename misleading image-pin-freshness gate to pin-lockstep ([d7b4120](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d7b4120be867e82ba52c051996124c2f90e6980f))


### Dependencies

* bump Fabro sandbox image to v0.37.1 to restore pin lockstep ([b2c63c2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b2c63c2985bec2fa0ad6ef0cca1dc5cd8156986f))

## [0.13.11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.10...v0.13.11) (2026-07-10)


### Bug Fixes

* restore strict shared wrapper_shape gate; revert B1 fork ([a8a69f0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8a69f0a14b763796e72064de8f5bf938f57b155))

## [0.13.10](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.9...v0.13.10) (2026-07-10)


### Bug Fixes

* burn down phase1 mechanical warnings ([6ee0118](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6ee011860a01c5d7e58ec32306152d806411cecb))

## [0.13.9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.8...v0.13.9) (2026-07-08)


### Bug Fixes

* repair codex plugin root resolver ([e17495a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e17495a12425f3ddb758bea2acc505d1a68c7867))

## [0.13.8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.7...v0.13.8) (2026-07-08)


### Bug Fixes

* unshadow Fabro's fresh sandbox token by projecting GITHUB_TOKEN ([06da7b8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/06da7b8114dd6d302ebaf2ffb5e97f70b17c2b07))

## [0.13.7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.6...v0.13.7) (2026-07-08)


### Bug Fixes

* supervise credential wrapper reexec ([e0b8a5b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e0b8a5b4fb56f561923e9df31e388903a0cfcf51))

## [0.13.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.5...v0.13.6) (2026-07-08)


### Bug Fixes

* guard Fabro sandbox image pin freshness ([4926b65](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/4926b65dde741361a310052b72c61c3ffac4393d))

## [0.13.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.4...v0.13.5) (2026-07-08)


### Bug Fixes

* fail fast on active real-work container ([fe48615](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fe4861576d08465df7e9d6390ac1057da028defb))

## [0.13.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.3...v0.13.4) (2026-07-08)


### Bug Fixes

* normalize beads open before ledger gate ([843b0c9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/843b0c994f28ca90639c2cf551aaa054aea3484d))

## [0.13.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.2...v0.13.3) (2026-07-08)


### Bug Fixes

* **needs-attention:** honor configured spec next argv ([506614d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/506614dab339bdf3c83e44bf8857e5f2595b0d1c))

## [0.13.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.1...v0.13.2) (2026-07-08)


### Bug Fixes

* **codex:** require binding cwd plugin identity ([bd8ca1a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd8ca1a323a87eb53c6185edba6cbd2519449c8c))

## [0.13.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.13.0...v0.13.1) (2026-07-08)


### Bug Fixes

* **needs-attention:** invoke spec-next cross-plane instead of emitting a pointer ([c39ed04](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c39ed0411ab82eb56eaa8e546d320c4243caceb9))

## [0.13.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.12.0...v0.13.0) (2026-07-06)


### Features

* add plan thread listing primitive ([cc093ea](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cc093ea41c990f4d8da1a6ae3c974740e17655c9))

## [0.12.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.11.2...v0.12.0) (2026-07-06)


### Features

* rename orchestrate operator to drive ([e0eabb2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e0eabb22aebadd190f92399cc72840e881c2acfc))

## [0.11.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.11.1...v0.11.2) (2026-07-05)


### Bug Fixes

* resolve pull-primary default branch ([a7218b4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a7218b49443a9dd58e0ea0a55cfefc861b114055))

## [0.11.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.11.0...v0.11.1) (2026-07-05)


### Bug Fixes

* refresh post-verdict github tokens ([dea771f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dea771fd09c7a4ae9df98f048e10cc951e076e07))

## [0.11.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.10.0...v0.11.0) (2026-07-05)


### Features

* inject ratified lessons into the dispatch brief (S2) ([71e137c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/71e137ce649cc7da430b846e136511d4a1f184f0))

## [0.10.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.9.6...v0.10.0) (2026-07-05)


### Features

* ratified-lessons reader for dispatch-brief injection (S1) ([a8a74f7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8a74f7d5ea55b839d79178e3279ee1ab9107429))

## [0.9.6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.9.5...v0.9.6) (2026-07-05)


### Bug Fixes

* guard dispatch surfaces from retired fleet pat ([150349c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/150349cfc0d5960e4cb36809b19cbfa5bf8aa01b))

## [0.9.5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.9.4...v0.9.5) (2026-07-05)


### Bug Fixes

* surface adopter wrapper credentials ([944c92a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/944c92a92bfb924462935cac3920eadaddce8e5a))

## [0.9.4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.9.3...v0.9.4) (2026-07-05)


### Bug Fixes

* make the fabro_bin default a smart resolver (home path, else PATH lookup) ([a2ac042](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a2ac0429fb0917fd5146f35467607231f279e703))

## [0.9.3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.9.2...v0.9.3) (2026-07-05)


### Bug Fixes

* resolve fabro_bin from config/env with absolute-path default and preflight-refuse before admission ([d0b5eef](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d0b5eefa5ca2881d1c3969b87987435b425d40af))

## [0.9.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.9.1...v0.9.2) (2026-07-04)


### Bug Fixes

* route shell beads commands through target repo ([e2d86c4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2d86c4838d321d58b2eb5ff11098c9f4eca0e2e))
* validate beads tenant through target repo ([7ebe4e6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7ebe4e640b84ca89904418480ce6222b6b8318dc))

## [0.9.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.9.0...v0.9.1) (2026-07-04)


### Bug Fixes

* project currency gate into dispatch overlay ([1e3df57](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1e3df57dbfee4c3e00a6b030b7392978b59c4a43))

## [0.9.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.8.2...v0.9.0) (2026-07-04)


### Features

* align orchestrate approval policy actions ([9503866](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/950386661a994fe6ed719cfb5edd4f20c5f03513))

## [0.8.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.8.1...v0.8.2) (2026-07-04)


### Bug Fixes

* dispatcher lessons_path moves to top-level loop-reflection-gate/ (livespec-gt7crt) ([c15f973](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c15f97339f115134d7fd8249d4d2d71a76b72387))

## [0.8.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.8.0...v0.8.1) (2026-07-03)


### Bug Fixes

* detect dispatcher self-update short paths ([190c68a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/190c68a9ec5356c02a49bd2653a3a97eef3135ce))
* preserve dispatcher self-update prefix matching ([51a46c8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/51a46c84a60a7a5c2b61a02cb93201f22a22f5e9))

## [0.8.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.7.0...v0.8.0) (2026-07-03)


### Features

* add orchestrate human valve action coverage ([a8d4e18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a8d4e18218c75966214f314047b10c1852216975))


### Bug Fixes

* require regroom merge evidence ([c8c4087](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c8c40877714d294ddff675f570352c2e127029b7))
* require regroom reject to revert merge ([9f7db0e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9f7db0eebe3220be840f2dabdf42612a31ed7681))

## [0.7.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.6.1...v0.7.0) (2026-07-03)


### Features

* route groom through backlog lifecycle ([bcc06f9](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bcc06f9b1802011e8d2f81f3967b7bc108015834))

## [0.6.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.6.0...v0.6.1) (2026-07-03)


### Bug Fixes

* route intake dor into lifecycle states ([ac0b477](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ac0b477df4668701d0977b40f0e8480f95ac42bf))

## [0.6.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.5.0...v0.6.0) (2026-07-03)


### Features

* add migrate tenant command ([e3cb24e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e3cb24e218103720606718014854a01582e11c45))

## [0.5.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.4.0...v0.5.0) (2026-07-03)


### Features

* route factory GitHub auth through the target credential_wrapper App-token provider ([296dadd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/296dadd5af595d8af3bf26735d9b859f646b0357))
* self-heal beads CLI credentials via credential_wrapper re-exec ([860f671](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/860f67162245e80c4a2f01d345c1b13f9a0bab5a))


### Bug Fixes

* derive + wire the status-conformance doctor gate ([cbc3399](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cbc33991dd8e65159ded7c3e1c5f890b48fcdb06))
* enforce lifecycle status ledger invariant ([53fff0d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/53fff0da20203d452679bc6f21937077526bde1f))
* fail fast on terminal merge checks ([65b84dd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/65b84dd1572be84cc03396097f4cf671a9c52fe1))
* map beads acceptance and notes ([1485fb1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1485fb188bad12c65df80ece6db802f41c1f7a4d))
* parse connection shaped PR checks ([9ebb43b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9ebb43b99b776e8783a68d57e39cb2cbc2b8ba48))
* parse context shaped PR checks ([5b1f68c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5b1f68c0635dac4fda57e23784b29889d9f560c3))
* per-wrapper required-credential sets so the mint CLI needs no tenant secret ([ceecd34](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ceecd34ece9eaf2e3f1db25dcb385ec6e3011683))
* provision core for post-merge janitor ([b87201d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b87201d66550f164990559abc0984c1396c84d9a))
* render spec id in dispatch goal ([2fd4efd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2fd4efd91ce920eb610f2f175d7113406fa75825))

## [0.4.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.3.2...v0.4.0) (2026-06-30)


### Features

* **token:** mint a GitHub App installation token in tested Python ([c1b0877](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c1b0877649fab1299d1b16c063f3d6cac305e6bd))
* **token:** wire the App-token CLI into the orchestrator entrypoint ([3ddde18](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3ddde180be08059c74f71f2b34c0d08aa759cf05))

## [0.3.2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.3.1...v0.3.2) (2026-06-30)


### Bug Fixes

* **dispatcher:** project LIVESPEC_CORE_PLUGIN_ROOT into the sandbox env so fleet janitors resolve core ([d62499b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d62499be673abd8939d0f0cbfd498174c3d8615f))

## [0.3.1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.3.0...v0.3.1) (2026-06-30)


### Bug Fixes

* **dispatcher:** make self-update + fleet-manifest projection clean no-ops on a read-only cache ([a0e4f45](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a0e4f45a13398afc3e8aa14b2743b7800c523d8c))
* **dispatcher:** resolve Fabro workflow + bin from the plugin root; ship workflow in payload ([be34561](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/be34561a31548e4bd34950b79973e575b5411625))

## [0.3.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.2.0...v0.3.0) (2026-06-29)


### Features

* **dispatcher:** admission valve + WIP cap + post-merge acceptance valves ([da61be6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da61be6d05a2bdf36eec32a99516fe036ee55f99))
* **plan:** add the plan skill (Planning Lane realization) (livespec-zs22.5) ([bb4a20b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bb4a20bd3e9248ea893947186150dad6d704d5b5))
* **work-items:** adopt v0.5.0 rank/7-state model + beads store adapter ([dfbb21e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/dfbb21e80a22b698a9cc83e7d4a57d8a7c26c72f))
* **work-items:** doctor work-item-state invariants (rank/assignee/blocked-reason) ([8bb59d5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8bb59d570bc0baedb267eebaabca6d6da909d524))
* **work-items:** list-work-items emits lane/lane_reason + filter=blocked lane semantics ([da3c46c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da3c46c3ec5319d9462201aab18ba19a305dc9ee))
* **work-items:** rebalance-ranks command + legacy-seed backfill primitive ([5d49d2b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5d49d2bc08f75c67686319dfd8c1f280c827bd74))


### Bug Fixes

* **dispatch:** anchor the run brief's repo line to the sandbox cwd ([e0baa28](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e0baa281337588d8c024b5cb46f9c4f5931e6d97))
* **dispatch:** size the Codex freshness gate to a realistic run budget ([7945c7e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7945c7e7d48cc0a648f6c47878f65037b4d3fe27))
* read fleet manifest 'fleet' key with legacy 'members' fallback ([e979d41](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e979d410566be9e8732e109efd30ecf52c4586e9))

## [0.2.0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/compare/v0.1.0...v0.2.0) (2026-06-24)


### Features

* **acceptance:** live Beads/Fabro greeting assertion ([5113c09](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5113c09fb3f7ead53c9da5fa5b6e61b7383e3e7c))
* add beads acceptance harness ([ad6fd1c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ad6fd1c890f413369a5a422e2babaadd12052353))
* add BeadsClient.add_comment write verb for reflection comment-bumps ([311fc6f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/311fc6f3dd7d82315179cefbd3d0dac268f6a405))
* add Codex cross-runtime surface + structural check (P3a) ([6212a61](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6212a615e2e8aff73bba41d6413de6bc0136ef94))
* add fresh-clone real-work dispatch substrate (W7 pe9u) ([2431d4d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2431d4d0b648fa4871856413cce4c0ed84b2510e))
* add orchestrate operator surface ([3f795f7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f795f79e6834a4362db1799341a081b836150d7))
* add the bin/dispatcher.py shebang wrapper for the Dispatcher CLI ([21855f2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/21855f277051b9d672aedc04082b2dff65cec350))
* add the bin/orchestrator.py shebang wrapper for the orchestrator contract CLI ([a9b50d0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a9b50d02ebc29880d8143cb57ead8ae6e0cb0f83))
* add the dispatcher CLI (ledger-check / dispatch / loop) realizing the Beads+Fabro orchestrator Dispatcher ([d49e763](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d49e763147507f72d8a6adf05bded0ea33265d18))
* add the orchestrator contract CLI (spec-reader / gap-capture / drift-capture) ([bd3fe96](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/bd3fe96afcac4a1d8518c92f30d492c14e219d4e))
* **close-work-item:** atomic close + resolution:completed wrapper ([9b77c5c](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9b77c5cea50bedbcdad4be9bf1cd78c7b4307b1f))
* coarse wall-clock stall watchdog for the fabro run (oyg) ([e8ce899](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e8ce899ed53d7c5541eb0e03c9ac0fc8bc927b08))
* containerized Beads/Dolt + Fabro orchestrator image (DinD) (livespec-impl-beads-8bc) ([f4e1c11](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f4e1c11321f0d562ee6278a997582f24afc37efb))
* convert dispatcher spend-COST gate into a report-only observability signal ([a9a3e6d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a9a3e6dd42e6df8fab6b00ba9eb9dbdb3dcd718f))
* **dev-tooling:** closed_item_integrity check rejects closed-but-unproven ([fc2c43b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fc2c43be694e430d8a604db2ffe98dd850904fc3))
* dispatcher arms the single shared live OTLP receiver at entry (29f.7 E1) ([50d144e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/50d144e5ff939fc1784fbd37ef7ee50873d4491b))
* Dispatcher bounces non-converging slice to needs-regroom (n5kina) ([1d8b049](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/1d8b0495ccc0fc80ca57a577689651626da643d8))
* Dispatcher refuses human-gated item, surfaces for maintainer (cjey2z) ([12593e5](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/12593e5e613e8c4ba9f9cf607e866b7a5bae8d78))
* dispatcher refuses to sandbox host-only self-machinery items (uvd) ([5870b56](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/5870b566ebb7ba81817cd76b70f4a4eb59b84efa))
* **dispatcher:** comments read verb on the BeadsClient seam ([79165b1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/79165b16cf9f9ffadb7be3ed8f827ecb56737123))
* **dispatcher:** credential via fabro {{ env }} interpolation; fail-fast on missing CLAUDE_CODE_OAUTH_TOKEN ([322947b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/322947b4d4303f18bcc7fdef8f6fa5163035b419))
* **dispatcher:** fold ledger comments into the dispatch goal + sizing warnings + long-haul fabro budget ([692fadd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/692fadded5af19b5fbe3b381a1dbcf8b4580a5b3))
* **dispatcher:** provision sandbox sibling clones + LIVESPEC_SIBLING_CLONES_ROOT ([e74b449](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e74b449bc7ed5fa632ad88b62ff3323c1643b848))
* **dispatcher:** rewire C-mode dispatch — sandbox-owned clone, credential overlay, blocked-aware engine ([b21c3eb](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b21c3ebba93fbc9daa31736e17f07f5a56541024))
* **dispatcher:** store-level work-item comments read ([a6d0a37](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a6d0a37ab3719ec2a90332a937a4ea7107ed1015))
* emit dispatcher calibration telemetry on the journal (yfsv4j) ([e2d7de2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2d7de247f417aab46d9909cce4c9e0b680845b2))
* extract implement+groom to shared prose; thin Claude+Codex bindings ([da654cc](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/da654cc3af341f90882fc0cc1f578ec0a76dd3cd))
* extract three capture ops to shared prose; thin Claude+Codex bindings ([8668208](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8668208bbb77b771eef9662db7687ba9295b80cf))
* fail-closed cost-observability seam for the dispatcher (5v9) ([09a5114](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09a51148651db5ceb4b57e308484e651d98fa539))
* fail-open ntfy alarm on terminal dispatcher failure (h1p) ([0ac7184](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0ac7184e0f592d86dbb8f8148aade801ce966ecc))
* freshness-gate the Codex subscription credential ([9e21ca6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9e21ca6417b1a724dd96984f666cae0cda9db268))
* groom front-end drafts read-only and files approved slices (6wksha) ([9976303](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/997630372d405643690dd75b9635406ce526683a))
* host-local OTLP enrich/scrub stage — 29f pipeline data plane (E1) ([31c0cd6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/31c0cd6bdf6363bfed2caa813acaa73bf4cb3440))
* in-sandbox CC OTel run-config overlay (29f.3) ([f4d3138](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f4d313888362401e16b5a2873a390447d8d4a7f0))
* intake Definition-of-Ready checklist tags captured items (v7p2sq) ([e0a15d8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e0a15d8ca40ba4e4c71bb296174b78141a60f2ff))
* live fail-closed dispatcher spend cap (per-run + per-session USD ceiling) ([11a5fd4](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/11a5fd4ab416198252392412e2bf714793b215fd))
* live OTLP/HTTP RECEIVE plane + metrics heartbeat (29f.7 E1) ([7f5698a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7f5698aa3c4f1a9dced3599ecb34751b4201fe09))
* mechanical loop-exit reflection module (fail-open, &lt;=60s; 29f.2) ([09c9234](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/09c923480da694eb3bad2c6ad53045eb31284909))
* metrics-heartbeat LivenessProbe — oyg watchdog deferred-PRIMARY (29f.6) ([b4c6969](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4c6969e7b0f48a6eb4dddd8e6ad15f822ba96cd))
* needs-regroom state machine (enter on DoR-fail/non-convergence; exit by filing ready slices) ([9a5593f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a5593f21d9293060ab697f76d4e68c69601bf6c))
* orchestrate operator-surface defaults (Scenario 17) ([023c98f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/023c98ffaa703b8143a5e225fc8fab949f52867c))
* out-of-band LLM reflector — runtime, dedup filing, lessons-PR, verdict spans ([c6ce363](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c6ce363ebf32dabc129418749fe98683d77a08f3))
* per-dispatch CC-token cost sink (livespec-impl-beads-efj) ([d10f5e2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d10f5e22335d7d41bdef121e6c1b9257360d2cfe))
* periodic calibration analysis pass proposes advisory ceiling thresholds ([455d9ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/455d9ed3764264307e2fb08a13cd8b1eff0b9823))
* pin OOB reflector to hosted Honeycomb MCP via --strict-mcp-config ([7b4b2d8](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7b4b2d8bcd2904d87e5b3784972dac991cab6806))
* project non-rotatable Codex credential snapshot ([e42c295](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e42c295b38920bd78554701010e0ab9dd34702c0))
* project the host Codex credential into the dispatch sandbox (Slice B) ([50bc862](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/50bc862728b9dccd5310ff4e95a04b3d3c25b693))
* pure CC-token cost pricing (livespec-impl-beads-efj) ([2e92b1d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e92b1dd792f53b147f7c9a19bbd22e37d35ff66))
* re-home the three spec-context work-item invariants as the Dispatcher spec-check surface ([abfa881](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/abfa88191f32d47fb2fa69d551078891c7193169))
* re-home the three stale-cleanup doctor checks as the Dispatcher janitor-check surface ([7a69c30](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7a69c3052c697dec2affd2bb249c2dd33f7b852b))
* shared fail-closed _otel_scrub single source of truth (29f E1) ([54a38a6](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/54a38a6fccd17da76f11eca96c04c20e6ce07a5a))
* single-source detector gap-id via shared livespec_spec_clauses ([55ae39e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/55ae39ee453b8016b95536296bef29bccf72648d))
* staged self-update + canary guards the dispatcher self-merge hazard (livespec-impl-beads-ddu) ([407a273](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/407a273659eebfb5451b8af03323633997a5a2b6))
* wire CC-token-derived cost into the spend cap (livespec-impl-beads-efj) ([95fd5f2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/95fd5f27db71f8fe4a2b8642b4fbd0e044664bd6))
* wire fail-open reflection stage into dispatcher loop/dispatch exit (29f.2) ([7676bc0](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/7676bc0c9f791b8e3ee1d974dca1f58fea209915))
* wire the fail-closed cost gate into the dispatch wave (5v9) ([b532df2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b532df264486157f99c55815141dc8c31104cb56))
* wire the out-of-band reflector as the 5th post-verdict stage ([c99756d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c99756d3222253b63d351454b5ede06394748053))


### Bug Fixes

* **acceptance:** assert greeting for positional or keyword-only greet ([e2ee88e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e2ee88ec0062625c4d84ddf0bfe9c2bec59ee6c5))
* align ShellBeadsClient per-command argv + show parsing with bd v1.0.5 ([c3954b7](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c3954b710b649ab8d77db60aa80f732818baa3cb))
* avoid canceling finished fabro runs ([c54c092](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c54c09209e43eea12eb091ac374aa3eaa5891f5c))
* derive work-item origin from gap_id instead of raising on missing origin label ([d1094d2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d1094d2021f6830617fdcddbbdcf55478582a328))
* **dispatcher:** compose next ranking in drain order (i3jiny) ([de5fae1](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/de5fae14ade4415a9ba8d31c88e6a61e0d8b2528))
* **dispatcher:** post-merge janitor runs in a fresh checkout of merged master ([ca6f7ed](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/ca6f7ed89643c6ee586ba05c6293b628cbda8458))
* **dispatcher:** project credential via run-scoped overlay, not {{ env }} interpolation ([d1a9dac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d1a9dac0fee621a87c48fc9efd2f26f8ad1fac75))
* drop brace token from implement-work-item preamble comment so the Fabro UI graph renders ([d52f69e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d52f69e025bd62652140fab58589e9efaa08eee3))
* escape MiniJinja delimiters in dispatcher goal text (livespec-impl-beads-ajv) ([10d61ca](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/10d61ca9b4869226d610b7bc2f9b760ba66dcbce))
* fetch renamed livespec fleet manifest ([cfdfb21](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/cfdfb217e57ac3cf4c17d1867b02450248820436))
* install canonical hooks before post-merge janitor checks (bd-ib-f3p6vg) ([f14c093](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f14c0931d6966af30b5812e787675c8bc504f1ca))
* item-specific loop dispatch honors requested item in autonomous mode ([9a2377f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a2377fc414f8da9c7613ad83ffce38b76d66ab8))
* let janitor install hooks without claude ([0ae52dd](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/0ae52dd1f398221a6dff31e2982a89d9b4937df9))
* make groom honor repo_target for cross-repo factory slices ([2341e78](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2341e7886e5f5024427704b4131fdd99a509f352))
* make the out-of-band reflector operationally ready (29f.8) ([8c75890](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/8c75890a0145c5a88221cfe33d35a92751bbe653))
* materialize depends_on as typed-dict local entries from blocks edges (v072 schema) ([d4bfa1d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d4bfa1d47efe1bce6b440aa28b60f5373945cb6c))
* mint work-item/memo ids from configured tenant prefix (bd v1.0.5) ([3f8beda](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/3f8beda49e632f091432aac7fb5f142f820087dd))
* pass bd --limit 0 in list_issues so enumeration isn't capped at 50 (li-e7b9ba) ([08fe56a](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/08fe56a3b0a46e0fa0a1e26f7205ece99a500797))
* persist non-local depends_on entries in the Beads store (bd-ib-v5fvqc) ([fe3737d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/fe3737dec63904954887bebce986ca6ce70cd21d))
* point reflector Honeycomb MCP at /mcp endpoint (29f.8) ([f57d1ff](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/f57d1ffc6cd74ddd24cfe90cec099632337f3930))
* regenerate beads metadata from clone config ([48a0f8e](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/48a0f8e050ad9939014801a019cc40dd8c4b043a))
* reject wrong-tenant --item before container/FABRO work starts ([b4d9385](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/b4d9385b4c87dddfde1d0970416dc522e5ff029e))
* relocate post-merge janitor checkout out of the /tmp coverage-omit venue ([151b7ac](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/151b7ac0acc3c90e554d2e002c344aa8ed42225c))
* require explicit connection.prefix in beads config loader (decoupled-prefix footgun) ([6f79bf3](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/6f79bf3a3bc0282ebd70c05cdbea1bba4483410f))
* resolve sibling_work_item dependencies when ranking readiness ([9a9958b](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/9a9958b8f8284c92a5f901bdc79c564fc8089b0f))
* **w7:** require github token projection ([d906b33](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/d906b33a8ea23b7509cd45ab1c7a9b101f1e931f))


### Refactoring

* consume shared livespec_runtime.work_items surface (livespec-6a4n) ([e031e6d](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/e031e6d30abd866d73dab0e56cb33d0a29e6d8e6))
* rename impl-beads Beads tenant to livespec-orch-beads-fabro (S8) ([2e8858f](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/2e8858f02fd1fca039ba450925ed21c4858a7d50))
* rename impl-beads plugin identity + skill namespace to livespec-orchestrator-beads-fabro (S10 Part A) ([a375cda](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/a375cda184166f9aa494c6096d8466a43edf255c))
* rename Python package livespec_impl_beads -&gt; livespec_orchestrator_beads_fabro ([c223fe2](https://github.com/thewoolleyman/livespec-orchestrator-beads-fabro/commit/c223fe20e776f65ae7773a425f2eaa62e724edd2))

## Changelog

All notable changes to this plugin are recorded here. This file is
auto-maintained by release-please; do not edit it by hand.
