# systemsettings

Pinned source v6.8.4 from annotated tag object `24ff26755cfb4b91cfc8c216345db92d62b1600f`, which resolves to commit `df8b049f853e204631b17fb6f602a75c80e43bf7` in [the upstream repository](https://invent.kde.org/plasma/systemsettings/-/tree/df8b049f853e204631b17fb6f602a75c80e43bf7).

Imported by `09fa348ab7f16160a15973ba4576fa72604c54dd` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `45bedf9149e54214074a68074d93c14003bc2e77`. Manifest entry `MANIFEST.md:79`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-only, LGPL-2.1-or-later, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:79`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/systemsettings/runner/CMakeLists.txt:1`
- `BSD-3-Clause` — `upstream/systemsettings/appiumtests/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/systemsettings/Messages.sh:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/systemsettings/app/MenuItem.cpp:8`
- `GPL-2.0-or-later` — `upstream/systemsettings/app/main.cpp:7`
- `LGPL-2.0-only` — `upstream/systemsettings/runner/systemsettingsrunner.h:5`
- `LGPL-2.1-or-later` — `upstream/systemsettings/runner/systemsettingsrunner.json.license:1`
- `MIT` — `upstream/systemsettings/appiumtests/apptest.py:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/systemsettings/app/main.cpp:74`
- `KDE Plasma` — `upstream/systemsettings/app/kdesystemsettings.desktop:146`
- `Plasma` — `upstream/systemsettings/app/qml/IntroPage.qml:44`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/systemsettings/CMakeLists.txt:14`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Auth Crash ItemViews ItemModels KCMUtils I18n KIO Service IconThemes WidgetsAddons WindowSystem XmlGui)` — `upstream/systemsettings/CMakeLists.txt:43`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/systemsettings/CMakeLists.txt:68`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Widgets Quick Qml QuickWidgets )` — `upstream/systemsettings/CMakeLists.txt:39`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/systemsettings/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/systemsettings/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/systemsettings/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:79`
