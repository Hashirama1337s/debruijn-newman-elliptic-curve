# PATCHES

Moki & Julio (AI-assisted) · version 1.0 (staged)

## In plain words

Almost every file under `bundle/` is a byte-for-byte copy of a file our computations and seats produced. This page lists
every copy that was changed, and how. There are two kinds of change. (1) **Path placeholders:** 42 text files named
folders of the machine they ran on; each such folder name is replaced by a placeholder such as `<LAB>`. This is exactly
reversible: `python tools/check_pins.py` restores each file in memory and checks it against the hash of the original,
and `tools/reproduce.py` restores them in its work folder before running anything. (2) **One redaction:** one referee
report named a temporary folder whose path contained a home-folder name; that path was removed. This is not reversible,
and the pin of that file can be checked only against the lab copy. No program was edited by hand, and no number in any
file was changed. The lab files themselves are untouched: everything was copied, nothing moved or deleted.

Files written for the release (not copies): `README.md`, `NOTE.md`, `PATCHES.md`, `CITATION.cff`, `SCORECARD.*`,
`figures/*`, `tools/reproduce.py`, `bundle/README.md`, `bundle/STATUS.md`, `bundle/CLEANROOM.md`, `bundle/LINT.txt`,
`bundle/seals/SEALS.md`. The release kit (`tools/check_pins.py`, `make_manifest.py`, `pathpatch.py`, `canon.py`) is
copied unchanged from our earlier releases.

Not shipped (and why): the coefficient array `bundle/probe/an_11a_eta.npy` (16 MB; `bundle/probe/ap_big.py` re-creates it
bit for bit, step S1 of `tools/reproduce.py`), the blind box seat's own copy `an_eta.npy` (16 MB; its `coeffs.py`
re-creates it), PARI's coefficient dump `ellan_11a_2e6.txt` (8 MB), the working copies made by the negative tests
(re-created by `negtests_e2a.py`), lock folders of the sweep driver, Python caches, pre-referee drafts (`*_v1_preref*`) and
two lab-internal helper files of the tail folder.

## Path placeholders (text copies)

Applied in this order; restored in reverse order.

| id | placeholder | stands for |
|---|---|---|
| R1 | `<MEMCAP>` | the lab's memory-cap launcher (38 characters; 6 replacements) |
| R2 | `<LABPY>` | the lab's ledger tool (35 characters; 1 replacements) |
| R3 | `<SEATS-WSL>` | the folder of the independent seats, as seen from WSL (28 characters; 3 replacements) |
| R4 | `<SEATS>` | the folder of the independent seats (blind replicator, blind box seat, blind twin, prior-art gate) (24 characters; 16 replacements) |
| R5 | `<LAB-WSL>` | the project folder, as seen from WSL (PARI run scripts) (18 characters; 3 replacements) |
| R6 | `<WEIGHT1-LAB>` | the project folder of our weight-1 record (33 characters; 1 replacements) |
| R7 | `<REPOS>` | the folder holding the lab's staged public repositories (24 characters; 1 replacements) |
| R8 | `<LAB>` | the project folder (this bundle's layout mirrors it) (14 characters; 26 replacements) |
| R9 | `<LAB-WIN>` | the project folder, Windows form (one traceback) (14 characters; 1 replacements) |
| R10 | `<SCRATCH>` | a referee's temporary working folder (not shipped) (18 characters; 3 replacements) |

## Patched files

| File | Pinned | Original sha256 | Patched sha256 | Entries (count) |
|---|---|---|---|---|
| bundle/REFEREE-THEOREM-1.md | yes | `eb7943e13d98d671735c5f81cad10951758371ac0f1963ca4dd9db49381a115d` | `c4d2fa6f8e23bd47d3eab1277c66a8b3a178928b05b9a0b2068773af1fcd6f40` | R10 x1 |
| bundle/THEOREM-EC.md | yes | `b99976765956ee3643b451aca5f2e1e075c0801195eadcb9e6170a2dd452f306` | `9fddd019d20ce24ecbb4d06a29d5f6f1496501442f6eb1f9c905115019b19606` | R4 x1 |
| bundle/blind-seats/REPLICATOR-SPEC.md | yes | `33e88385bd6c6b9e9b9a436ec2904f2421d09ef0efc5b3dbc04ef12cfe3bca3a` | `eb9324941f611e1ef5a16efe7bfb3798f977ae68d41aab04e247c8f192af7b59` | R4 x1, R6 x1, R7 x1, R8 x4 |
| bundle/blind-seats/boxblind/RESULT.md | yes | `880a63bdb2b24db153f5fda0d2b9f460f8dee23a4a3c12f8dd5c41aa2c33f6a2` | `9ccbd649dfaa8bc949bfb512911d7d76374b47160a7fd45295b4b47bfa3042ce` | R10 x1 |
| bundle/blind-seats/boxblind/assemble.py | yes | `e4fa39e68cb885a62bb60cec77b895c7427ebfd8a2b9af57402b443e34f77cba` | `84ee771774e277231922d6649d5dfd156a9cc22cda4eb823ff07fefebb95422f` | R4 x1 |
| bundle/blind-seats/boxblind/boxlib.py | yes | `0b0240a89c4832fd6838c8bfc055393ca6af992552384b4d48bca756332ef02f` | `7735d7fb725260932c37ed8be7b544035ea367266622be3756513f7f14bb50ed` | R4 x1 |
| bundle/blind-seats/boxblind/coeffs.py | yes | `231eb8582e611f9a9e9fcb7c5f26fa126c5f6477a4b670e573805fd9bcee488e` | `e4f7edda6053e82fe46a1909c0ec77fad4112aba3bee80d3683520b5bdc4892a` | R4 x1 |
| bundle/blind-seats/boxblind/pari_an.py | yes | `664eb7f4ccbb37f88cf558ea496f62b2a9e2ebf5534b3f928a6a2f00fd033f3e` | `bb1a700cd33e5a861225703f2912923dbd3f928fc52935c12e56ba3c1eedd201` | R3 x1 |
| bundle/blind-seats/boxblind/truth_pari.py | yes | `94c6aa91aa2a706257c99106689079f6ffa277acb05461d5b913c498d3ed34be` | `2c5aea7fbb4a7a8e801f6126a3e9e5621a748f183f4e755b5a8b9148ce0d0c9d` | R3 x1 |
| bundle/blind-seats/replicator/RESULT.md | yes | `d77344cac6100ca3c5d0316e046436c2a28553b5cbf4a151afe29b94a21cd4ac` | `43adef8c1d96e8b22850fedd922dbe538d97d57c925311af9ce4d9d621217eb9` | R4 x1, R8 x2 |
| bundle/blind-seats/replicator/RESULT_PROSE.txt | yes | `d20fdaae91e2496116f2290a6fff0af564714b240323de2ae67c918128e1de9e` | `95bdf0f44df8d1aad6e8e975efcde9060044e4896ef2d5b05602a0d9a9d0961c` | R4 x1, R8 x2 |
| bundle/blind-seats/replicator/run_f1_batch.sh | yes | `98306ba3a705bd70dce86c40bfdaae7aa1c9a4072e08d2977838e1e57393df29` | `825d0f150679b7d18c8debe90ec726c7b935e21f0e32cb44cb59bcc41a340720` | R3 x1 |
| bundle/blind-seats/twin/TAIL-LEMMA-TWIN.md | yes | `72207c34126d76ce114afb346ef62542d7f245be5b96f6e44c3cc08c36a4608c` | `7599a247246f082a448a0dc2e7426f3a1d6db0ac6bf6b65cb7d7db568de4601f` | R8 x1 |
| bundle/blind-seats/twin/tail_bound.py | yes | `8a6f736f792d111dc24d18b70513ee34aa561339507b4ca7651aa8642e20a046` | `1fec1741cd01782b31aa82b51208462ecf455bd1a475dc1870ff4c6d51dbbe05` | R1 x1 |
| bundle/blind-seats/twin/tail_bound2.py | yes | `102c9ab2f19d83e3f188512a0e2cd2688376cc6dd5778bcc06b9d1723af67aca` | `6801750fc02b7acca059e6a9ebb1a320107290fa0963f4d82e35736b98842575` | R1 x1 |
| bundle/e2/LAUNCH-E2.md | yes | `eee6440f312d48184fd4ba6624fe9a74b8536f290a51ca1409d06aeccfc53cfc` | `1a30d628303774c2a44b5071ed683d9717993199ea2fc3393d66cfc089e0d725` | R1 x1, R2 x1, R8 x1 |
| bundle/e2/run_e2.sh | yes | `b95a6fcca56d719cb2b084d7f34b03b930653d578105601a386025e715973ace` | `57b34db56fc50bbaf981b31ff2f663f9b54ffae22871ea9d60d66b23919bcafa` | R1 x1, R8 x1 |
| bundle/e2/run_queue_e2.sh | yes | `a90b79c54d7833995783aef5820ffa32bfa1db9d733a15a5d3a2465361af13ee` | `dff7a317af112386953594b1ed3c95e175aa6514ac792788d1320642a0d008e5` | R8 x2 |
| bundle/e2/watch_e2.sh | yes | `dae45495bfb6039cafe83426ef8f0449b588dd44ef292c003f6972c6f273f8d7` | `abf962a446aab80ea37994d95c97770651089293d1100b7d22eab81200720bfe` | R8 x1 |
| bundle/e3/refuse_e3.log | yes | `7e64817f01a0f2f40a7ab444ab2c9fdcc511f54c9c003bbd2f1f6119d84bbf6a` | `9c84c23c7534c3b4ff5895decea6dd79cc053015cd52a42157d6bba9acf86fde` | R9 x1 |
| bundle/e3/run_pred.sh | yes | `793897bcb9e590e98c6377e7ec37e7962150d1c69755f0ebbfb597a2ddadaef9` | `206ca2673e9cbd93a854fc2094527580c67a30f8538a7fb390a5502aaa296f83` | R5 x1 |
| bundle/e3/run_pred3.sh | yes | `a7345d11225720db3d7dcc9d670728ea1d7ae300f3ad66e66d3ae2a6de570d44` | `99638a2a1c04bb769a4649fbe8b400100a4e43ce51644ab8479d95f8c6cc8c1d` | R5 x1 |
| bundle/e3/run_pred3b.sh | yes | `ca687813e344d766970230bc15aaca89a67ca7d0d55240cfbddc5db8fc75a551` | `0c94bdbc7fbb1ab4370a6c1ccb6109e387a6ea90caf0028a72a9b6b417b1c2f4` | R5 x1 |
| bundle/e5/BAR-E5-BOXBLIND-amend1.md | yes | `ff8eb176e77a221866ff38dfc5d5a43981a5002c3978a3a2c8026cf2ae0faed8` | `7c365b6210057ee6201043a3b93f692f635da249ca28eea5d0e10b3db9e211cf` | R4 x1 |
| bundle/e5/BAR-E5-BOXBLIND.md | yes | `494b54c11e8c0a518ab549f10b9490c0a5825196aa067a6e704f0e075f981c8e` | `40493c45dee4e257dff2580c76494d98e4609ab6b8889fb5231eef806303da42` | R4 x1 |
| bundle/e5/blind_norm.json | yes | `6a7348fd80e869233b0b4ad81c258d916b90ec575d2179933173f0e616fddf0b` | `f731a18883f84e457150d5b99704efd800a6f6cff9647c893448afd4c3bb8447` | R4 x1 |
| bundle/tail/REFEREE-TAIL-1.md | yes | `d08cc95ed21ddeba65fd3dd47bac00f6d76300817198790fb59822955f7dd001` | `0ffa0341100e32dddb5cc5436e8483ad2aa78003b7ac730dd821db8fe76618dd` | R10 x1 |
| bundle/tail/TAIL-LEMMA-EC.md | yes | `eafe57f2541dbcca2527b9142b3eaa7c5cf6e83347f4691a08542a0cf8b5a803` | `5343d6fde6a7ce6e9888bbb00516fbf8472fa19c55f0c6c80eae76f73af61dd0` | R8 x2 |
| bundle/tail/referee1/ref_ea_split.py | yes | `1481ff022b0539dba073a714c051f3e79c57535c44f88dfa0198576fb7695184` | `4458cb447c76cd551cd19b8739db758c2bbeb553fb6f3ab706818e4c0d5c1b95` | R8 x1 |
| bundle/tail/referee1/ref_mid_estimate.py | yes | `28a4cabb66709cb9bed6943edcdd53fd6d209090717306045cc1347a7b89b643` | `1f89ef2d505dd7a5063a64f232e181b6d8633b5feff2c6d9e3badfa459a28e06` | R8 x1 |
| bundle/tail/referee1/ref_null_teeth.py | yes | `24652415717c6c1c66f9355e5837837d92a031e9bb3038f9f1ac6ee72178f683` | `5ba13a0cf84cde0f39caee2a404a533647906f6e84f17d3aaeb982ecb6ef3107` | R8 x1 |
| bundle/tail/referee1/ref_spot_check.py | yes | `ed471e6dc0a2322d5994a3dd8bc1750b2488f8e59709bff7b1b4b4a9a0c0ac5e` | `b06e1a886949b8d0450920f117fe68f1a18496e6d8f1630f0bad075d304fefdb` | R8 x1 |
| bundle/tail/referee2/refA.py | yes | `2aaca6d24bd317593614c9a9d51bc5c43360ddfaa000b802250f5e38f11b9639` | `4d2306dbda18f95ca9d861d40fff0c9bb5915a33b3062744ca7e910f9810ebb1` | R8 x1 |
| bundle/tail/referee2/refAD.py | yes | `61c60b4eae435f4ab0deac2069dbef62e83dc36f53ae2c88f677f22ddba4bb7c` | `159cda5c5ca5bdd2a1d88962391303b8887762f97d3d9e0ad0983c4d1ba91d51` | R4 x1, R8 x1 |
| bundle/tail/referee2/refB.py | yes | `fbf13bc9c9434ee7d3a023b33192371bfc8eb78ff46b6054252cac675931e2ee` | `a9ea3f78f1ba8b7f44e29de70842a186662228b4736a092c2693189ec9313193` | R4 x1 |
| bundle/tail/referee2/refTruth.py | yes | `4f720afe643fc1fde6d620279a03e901e9cc42ee036e1389126b39ea718c6ae3` | `7fd78b922b8a87e6dafccb0f6ff19803a3b2c9be2b701b1b38d3edc140919bbc` | R4 x1, R8 x1 |
| bundle/tail/referee2/refTruthN.py | yes | `fbca8ff54d8044f0ec8d0c02f950a6799b7d7d94ba4126f503cfb932f4ccf99a` | `84fcb40e1535b6442c4b7ef2e1e27c48af83b6f762a01aa20e7d933a631e4f7a` | R4 x1 |
| bundle/tail/run_e1_resume.sh | yes | `05ffa2aef9030ff784ee3ff78d5d3a324aead662548f9c255e20f28006358ca2` | `429be0d5e52aca39a1d88f878c6ea481f6a689dc86f36bb97d5e8c761fb1fbfd` | R8 x1 |
| bundle/tail/run_e1_sweep.sh | yes | `ae83a0a44951fe27b6568c2c4c232cef77fa98d33715fe108c65f460091492a1` | `8227f73dd5c7627e1ce9b1b4f8c8f197dc4130a8e7a0a55d5a4ebbdddc41611f` | R1 x1, R8 x1 |
| bundle/xcheck/BAR-E4-XCHECK.md | yes | `44be33c4bb0583242c74b094f399eae336efbd3c6f948d0ed9212914d20157c5` | `ae3c7d3acc9c083389a532ac7d82adaaaa3bb4b17167ef2d0a1237440a278beb` | R4 x1 |
| bundle/xcheck/results/blind_norm.json | yes | `7ef9aba1b69eec006d87e3499e804b47c054c868e2e7de9e70546ae7f3d60ca0` | `b5ae260c5397a5558c03dec653c403e1e3c1b00518fc1d9269810694517f79fa` | R4 x1 |
| bundle/xcheck/run_e4.sh | yes | `ef7a9e6d7604de5c7cad5eaa3837cafee249f768af1edc9b3e079d216d4f9a40` | `d76eb9ca594247f6c3f801a513f54f267a85f9b8cceedf21f1fdd5d6e0e485a8` | R1 x1, R8 x1 |

## Redacted (irreversible)

Personal details are not encoded anywhere; they were removed, and the removed text cannot be recovered from this package. `tools/check_pins.py` reports this file as REDACTED: its pin is the hash of the lab copy.

| File | What was removed | How | Lab-original sha256 | sha256 as shipped |
|---|---|---|---|---|
| bundle/tail/REFEREE-TAIL-2-CROSS.md | the path of the referee's temporary working folder (it contained a home-folder name), in line 4 | replaced by "[a temporary folder of the working machine; name removed]" | `5243c587bcc59d8c788148a0af79f2f176e53f542abfe583e9028ad89131b489` | `f227d38cbb586407c764edf743b8bf5df212fa672c525c74584d8bf7fbb4ec26` |
