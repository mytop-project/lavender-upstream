# ksshaskpass

Pinned source v6.8.4 from annotated tag object `92a244821e0d895b10d44e2c4ce1946f75f06f32`, which resolves to commit `9796105334af2ba4940072b468fdff387d17d23f` in [the upstream repository](https://invent.kde.org/plasma/ksshaskpass/-/tree/9796105334af2ba4940072b468fdff387d17d23f).

Imported by `52f255a5ea087b4665e916fbff83e93400ba81d5` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `dd850993d2d9115ced50f4515797feccb651a073`. Manifest entry `MANIFEST.md:33`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-or-later. `MANIFEST.md:33`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/ksshaskpass/src/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/ksshaskpass/org.kde.ksshaskpass.desktop:1`
- `GPL-2.0-or-later` — `upstream/ksshaskpass/src/main.cpp:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/ksshaskpass/src/main.cpp:69`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/ksshaskpass/CMakeLists.txt:15`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons I18n WidgetsAddons )` — `upstream/ksshaskpass/CMakeLists.txt:39`
- `find_package(KF6DocTools)` — `upstream/ksshaskpass/CMakeLists.txt:46`
- `find_package(Qt6  ${QT_MIN_VERSION} REQUIRED COMPONENTS Core)` — `upstream/ksshaskpass/CMakeLists.txt:28`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Test)` — `upstream/ksshaskpass/CMakeLists.txt:32`
- `find_package(Qt6Keychain ${QT_KEYCHAIN_MIN_VERSION} REQUIRED)` — `upstream/ksshaskpass/CMakeLists.txt:35`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/ksshaskpass/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/ksshaskpass/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/ksshaskpass/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed secrets (mytop-secrets) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:33`
