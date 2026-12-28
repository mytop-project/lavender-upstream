# plymouth-kcm

Pinned source v6.8.4 from annotated tag object `53cc3fea76c460b54d9679997d4c5a16f065d595`, which resolves to commit `57806c1770650a56c6d904efdcab0cf7bc0cafaa` in [the upstream repository](https://invent.kde.org/plasma/plymouth-kcm/-/tree/57806c1770650a56c6d904efdcab0cf7bc0cafaa).

Imported by `1180777d7066a4037f96ce2af4b1c7efbc3885fb` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `a0329b6cc01ec9a938c2492ca3d5978f76c21940`. Manifest entry `MANIFEST.md:72`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC0-1.0, GPL-2.0-or-later. `MANIFEST.md:72`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plymouth-kcm/cmake/FindPlymouth.cmake:3`
- `GPL-2.0-or-later` — `upstream/plymouth-kcm/src/kcm.h:5`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:72`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plymouth-kcm/CMakeLists.txt:17`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Auth Archive NewStuff NewStuffCore KIO I18n Config KCMUtils)` — `upstream/plymouth-kcm/CMakeLists.txt:34`
- `find_package(PkgConfig REQUIRED)` — `upstream/plymouth-kcm/cmake/FindPlymouth.cmake:5`
- `find_package(Plymouth REQUIRED)` — `upstream/plymouth-kcm/CMakeLists.txt:37`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED NO_MODULE COMPONENTS Core Qml Quick Test Gui)` — `upstream/plymouth-kcm/CMakeLists.txt:32`
- `pkg_check_modules(Plymouth ply-boot-client ply-splash-core)` — `upstream/plymouth-kcm/cmake/FindPlymouth.cmake:7`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plymouth-kcm/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plymouth-kcm/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/plymouth-kcm/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:72`
