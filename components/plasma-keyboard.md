# plasma-keyboard

Pinned source v6.8.4 from annotated tag object `bd984eb15e4aeb1441bfc10dbc569311a5a7d818`, which resolves to commit `59b11b58aec814c4311edb3eaa071edbe778c298` in [the upstream repository](https://invent.kde.org/plasma/plasma-keyboard/-/tree/59b11b58aec814c4311edb3eaa071edbe778c298).

Imported by `5435c8a89d4810c5a138f1257b107fda0abc3cd5` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `c126e06499b9b882cb08b4412a81abe0d3d07554`. Manifest entry `MANIFEST.md:57`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, FSFAP, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, LicenseRef-Qt-Commercial. `MANIFEST.md:57`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-keyboard/CMakeLists.txt:2`
- `BSD-3-Clause` — `upstream/plasma-keyboard/CMakePresets.json.license:2`
- `FSFAP` — `upstream/plasma-keyboard/src/org.kde.plasma.keyboard.metainfo.xml:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-keyboard/src/main.cpp:5`
- `GPL-2.0-or-later` — `upstream/plasma-keyboard/autotests/mockinputmethodcompositor.cpp:2`
- `GPL-3.0-only` — `upstream/plasma-keyboard/src/sounds/keyboard_tick2_quiet.wav.license:2`
- `GPL-3.0-or-later` — `upstream/plasma-keyboard/src/dbus/org.sigxcpu.Feedback.xml:4`
- `LGPL-2.1-only` — `upstream/plasma-keyboard/src/qwaylandinputpanelsurface.cpp:5`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-keyboard/src/vibration.h:2`
- `LicenseRef-Qt-Commercial OR GPL-3.0-only` — `upstream/plasma-keyboard/src/layouts/ar_AR/main.qml:2`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-keyboard/src/org.kde.plasma.keyboard.metainfo.xml:311`
- `Plasma` — `upstream/plasma-keyboard/src/main.cpp:47`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED)` — `upstream/plasma-keyboard/CMakeLists.txt:17`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons I18n KCMUtils Config Crash )` — `upstream/plasma-keyboard/CMakeLists.txt:49`
- `find_package(PkgConfig REQUIRED)` — `upstream/plasma-keyboard/CMakeLists.txt:65`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-keyboard/CMakeLists.txt:57`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Core Gui Qml VirtualKeyboard WaylandClient )` — `upstream/plasma-keyboard/CMakeLists.txt:38`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-keyboard/CMakeLists.txt:46`
- `find_package(Qt6WaylandClientPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-keyboard/CMakeLists.txt:47`
- `find_package(QtWaylandScanner REQUIRED ${QT_MIN_VERSION})` — `upstream/plasma-keyboard/CMakeLists.txt:69`
- `find_package(Wayland 1.2 REQUIRED COMPONENTS Client)` — `upstream/plasma-keyboard/CMakeLists.txt:68`
- `find_package(WaylandProtocols 1.19 REQUIRED)` — `upstream/plasma-keyboard/CMakeLists.txt:70`
- `pkg_check_modules(XKBCommon REQUIRED IMPORTED_TARGET xkbcommon)` — `upstream/plasma-keyboard/CMakeLists.txt:66`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-keyboard/CMakeLists.txt:1`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `zwp_input_method_context_v1` — `upstream/plasma-keyboard/src/inputmethod.cpp:65`
- `zwp_input_method_v1` — `upstream/plasma-keyboard/src/inputmethod_p.h:25`
- `zwp_input_panel_surface_v1` — `upstream/plasma-keyboard/src/qwaylandinputpanelsurface.cpp:18`
- `zwp_input_panel_v1` — `upstream/plasma-keyboard/src/qwaylandinputpanelshellintegration_p.h:16`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.sigxcpu.Feedback` — `upstream/plasma-keyboard/src/vibration.cpp:18`
- `org.sigxcpu.Feedback.Haptic` — `upstream/plasma-keyboard/src/dbus/org.sigxcpu.Feedback.Haptic.xml:16`

## Disposition

`fork-later` — Review adaptation of the proposed keyboard (mytop-keyboard) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:57`
