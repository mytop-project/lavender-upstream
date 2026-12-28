# union

Pinned source v6.8.4 from annotated tag object `b8e0760ffb2a68ff45ad9ce6671e2fc27dfc7bb3`, which resolves to commit `a35956722b55c397740dcdd523062243576c74ee` in [the upstream repository](https://invent.kde.org/plasma/union/-/tree/a35956722b55c397740dcdd523062243576c74ee).

Imported by `b2a4df0d1984ffefcc3da495a62c9fd2fbc65a4e` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `34daf7a64f9ed41f9b8e2410f13d8c1a75672739`. Manifest entry `MANIFEST.md:80`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC0-1.0, GPL-2.0-only, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:80`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/union/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/union/REUSE.toml:1`
- `LGPL-2.0-or-later` — `upstream/union/src/output/kirigami/Heading.qml:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/union/src/Color.h:1`
- `LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only` — `upstream/union/src/output/qtquick/style/Dial.qml:1`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:80`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} NO_MODULE)` — `upstream/union/CMakeLists.txt:13`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons GuiAddons Config IconThemes ColorScheme)` — `upstream/union/CMakeLists.txt:71`
- `find_package(KF6 COMPONENTS Archive ColorScheme Config REQUIRED)` — `upstream/union/CMakeLists.txt:98`
- `find_package(KF6Kirigami REQUIRED)` — `upstream/union/CMakeLists.txt:66`
- `find_package(KF6KirigamiPlatform ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/union/CMakeLists.txt:88`
- `find_package(Plasma REQUIRED)` — `upstream/union/CMakeLists.txt:99`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core Gui)` — `upstream/union/CMakeLists.txt:58`
- `find_package(Qt6DBus ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/union/CMakeLists.txt:104`
- `find_package(Qt6Quick ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/union/CMakeLists.txt:78`
- `find_package(Qt6QuickControls2 ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/union/CMakeLists.txt:79`
- `find_package(Qt6QuickTest REQUIRED)` — `upstream/union/CMakeLists.txt:62`
- `find_package(Qt6ShaderTools ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/union/CMakeLists.txt:80`
- `find_package(Qt6Svg ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/union/CMakeLists.txt:97`
- `find_package(Qt6Test REQUIRED)` — `upstream/union/CMakeLists.txt:61`
- `find_package(Qt6Widgets ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/union/CMakeLists.txt:84`
- `find_package(ZLIB REQUIRED)` — `upstream/union/CMakeLists.txt:108`
- `find_package(cxx-rust-cssparser ${CSS_PARSER_VERSION} REQUIRED)` — `upstream/union/CMakeLists.txt:93`
- `find_package(ryml REQUIRED)` — `upstream/union/CMakeLists.txt:100`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/union/CMakeLists.txt:1`

- `"wayland-org.kde.kwin.qpa",` — `upstream/union/src/platform/plasma/metadata.json:7`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/union/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/union/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:80`
