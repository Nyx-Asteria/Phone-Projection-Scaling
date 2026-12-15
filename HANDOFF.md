## 2026-12-15 — 1.0.2 recovery scope

Target DL322 USA 260903, HMG-API >=1.1.0; remove hardcoded whole-core fingerprint gate while retaining native recipe verification. Review INFO ownership and standalone fallback; preserve scale controls and Android Auto. Improve Core status/warning/error logging and preserve any existing detailed output and folder separation, with matching SPARK manifest. Defer remaining physical acceptance to 1.0.3 and CPI to coordinated future work. No publication.

# PPS 1.0.1 — signing migration

Owner lost old MOD_KEY/MOD_KEY_PUB and approved NCPU signer. Replace old fixed UUID with mandatory operator-configured expected UUID; verify signed contents against it. Branch 1.0 workflow now CI-only by default, explicit manual signed internal candidate, no release permission or auto-publish. SIGNING_HANDOFF.md covers secrets, migration and acceptance. Prior 276c096 CI passed, new CI pending. No private key accessed, no signer UUID assumed, no release. Source implementation unchanged.

# PPS 1.0.1 — version correction (2026-11-30)

Owner confirmed compatibility fix belongs in 1.0.1; update manifest, development README and release notes. Prior 1e53d04 CI 46505552500 passed. Existing v1.0.0 tag/assets unchanged. No new release or tag; disposable CI build only. New NCPU manifest still pending; final combined/standalone validation required. Historical scope below superseded only in version target.

# PPS 1.0 development handoff — 2026-11-30

Owner requested NCPU package-name compatibility in 1.0.0. Active development branch 1.0 based on bd57be364d95d9542b5aaf81269fa2b8dc1d35e2. Existing published v1.0.0 tag resolves to 150962a2624f9b855ab6c41d3d5a631cdb7cbd30; preserve its tag/assets. Manifest version remains 1.0.0 for internal integration, no republishing or version bump authorized. Source NCPU 1.0 at dade1cee03cd3526d934f09947e0cecbe19ee4d6 still has legacy ID; HANDOFF explicitly specifies intended nyx-carplay-ultra and requirement to recognize both IDs. Do not modify NCPU.

## This milestone
Recognize enabled legacy carplay-ultra-lite-k5 and future nyx-carplay-ultra as INFO owners. Missing entry is inactive; malformed enabled state fails closed via existing exception path. Keep native recipe, AA density, settings and 0x9c20 arbitration unchanged. Added 9-state ownership matrix and unreadable-state regression; existing scale/native checks remain. Development branch CI builds with disposable test signer only; release gate unchanged on main/tag, no public release. Never install disposable artifacts over permanent signed packages. Permanent author UUID and keys unchanged. CI pending at commit. No vehicle test.

## Next
Verify CI and communicate contract to NCPU; when actual new-ID manifest and hosted PPS setting consumer are committed, verify both combined and standalone behavior including both IDs, enable/disable/restart and 50/75/100% scaling. No /info redesign until future NWP 1.1. Do not replace an existing immutable 1.0.0 release; agree distribution strategy if standalone stable update required. Mirror private research handoff each commit.
