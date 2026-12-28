# kwallet-pam

Pinned source v6.8.4 from annotated tag object `b024fe1e970e0fb8f8f661077e9217834879f9b7`, which resolves to commit `b774335788c369b879e5141a61c3b7c1ac6b610f` in [the upstream repository](https://invent.kde.org/plasma/kwallet-pam/-/tree/b774335788c369b879e5141a61c3b7c1ac6b610f).

Imported by `eb9d690a5f203dc29fb76e6cde6facb0cacefd0d` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `e7085228409e5d6978d47b8da955be252504e2ec`. Manifest entry `MANIFEST.md:36`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, LGPL-2.1-or-later. `MANIFEST.md:36`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/kwallet-pam/cmake/modules/FindPAM.cmake:8`
- `LGPL-2.1-or-later` — `upstream/kwallet-pam/pam_darwin.c:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:36`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(DL_LIBRARY dl)` — `upstream/kwallet-pam/cmake/modules/FindPAM.cmake:17`
- `find_library(PAM_LIBRARY pam)` — `upstream/kwallet-pam/cmake/modules/FindPAM.cmake:16`
- `find_package (ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kwallet-pam/CMakeLists.txt:10`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Wallet )` — `upstream/kwallet-pam/CMakeLists.txt:50`
- `find_package(PAM REQUIRED)` — `upstream/kwallet-pam/CMakeLists.txt:20`
- `find_package(PkgConfig REQUIRED)` — `upstream/kwallet-pam/CMakeLists.txt:21`
- `pkg_check_modules(LIBGCRYPT REQUIRED IMPORTED_TARGET libgcrypt)` — `upstream/kwallet-pam/CMakeLists.txt:22`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kwallet-pam/CMakeLists.txt:1`

- `After=plasma-kwin_wayland.service plasma-kcminit.service` — `upstream/kwallet-pam/plasma-kwallet-pam.service.in:5`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kwallet-pam/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/kwallet-pam/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed secrets (mytop-secrets) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:36`
