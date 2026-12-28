# plasma-nano

Pinned source v6.8.4 from annotated tag object `ce656300bd7ecc7a6437ea225674183c946415ff`, which resolves to commit `78fec33d85cb7c2c7469900929aa74f1fa4109c7` in [the upstream repository](https://invent.kde.org/plasma/plasma-nano/-/tree/78fec33d85cb7c2c7469900929aa74f1fa4109c7).

Imported by `9c4379e35194dc1ddb4f78edfe33299136fdd582` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `6d97c147b06cc3b21365293d4569f93de597a5a8`. Manifest entry `MANIFEST.md:60`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later, LGPL-2.0-or-later, MIT. `MANIFEST.md:60`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-or-later` — `upstream/plasma-nano/shell/contents/loader.qml:5`
- `LGPL-2.0-or-later` — `upstream/plasma-nano/components/startupnotifier.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:60`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-nano/CMakeLists.txt:19`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS WindowSystem I18n Service ItemModels)` — `upstream/plasma-nano/CMakeLists.txt:38`
- `find_package(KWayland ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-nano/CMakeLists.txt:40`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-nano/CMakeLists.txt:39`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core Gui Qml Quick Svg)` — `upstream/plasma-nano/CMakeLists.txt:37`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-nano/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-nano/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/plasma-nano/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed mobile and other shells (plasma-mobile fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:60`
