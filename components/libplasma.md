# libplasma

Pinned source v6.8.4 from annotated tag object `82364a4b7be4d7e2d3118ce96c47eb38095db343`, which resolves to commit `3e0d12038f6e78a8f5f7cefeb1b1a7e5bd969f0c` in [the upstream repository](https://invent.kde.org/plasma/libplasma/-/tree/3e0d12038f6e78a8f5f7cefeb1b1a7e5bd969f0c).

Imported by `dde2cefbfe445d8324d06708ade1d27975e0d197` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `1e63d227d1be345dd9e4bfd98ec1a2a74d578cfb`. Manifest entry `MANIFEST.md:44`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, LicenseRef-Qt-Commercial, Qt-LGPL-exception-1.1. `MANIFEST.md:44`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/libplasma/templates/cpp-plasmoid6/Messages.sh:2`
- `BSD-3-Clause` — `upstream/libplasma/autotests/declarativetests/CMakeLists.txt:2`
- `CC0-1.0` — `upstream/libplasma/templates/qml-plasmoid6/metadata.json.license:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/libplasma/examples/shell/main.cpp:4`
- `GPL-2.0-or-later` — `upstream/libplasma/tests/dialog.qml:4`
- `LGPL-2.0-or-later` — `upstream/libplasma/tests/frames.qml:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/libplasma/tests/buttons_pc3.0.qml:3`
- `LGPL-2.1-only WITH Qt-LGPL-exception-1.1` — `upstream/libplasma/autotests/dynamictreemodel.h:7`
- `LGPL-2.1-or-later` — `upstream/libplasma/autotests/declarativetests/qmltest.cpp:2`
- `LGPL-3.0-only OR GPL-2.0-or-later` — `upstream/libplasma/src/declarativeimports/plasmacomponents3/ScrollView.qml:5`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Plasma` — `upstream/libplasma/src/plasmaquick/appletquickitem.cpp:578`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(7z)` — `upstream/libplasma/src/desktoptheme/CMakeLists.txt:6`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/libplasma/CMakeLists.txt:13`
- `find_package(ECM 6.0.0 REQUIRED NO_MODULE)` — `upstream/libplasma/templates/plasma6-wallpaper/CMakeLists.txt:8`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons GlobalAccel GuiAddons I18n IconThemes KIO WindowSystem Notifications Package KirigamiPlatform)` — `upstream/libplasma/CMakeLists.txt:50`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config)` — `upstream/libplasma/templates/qml-plasmoid6/CMakeLists.txt:18`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n Config )` — `upstream/libplasma/templates/cpp-plasmoid6/CMakeLists.txt:24`
- `find_package(KF6 REQUIRED COMPONENTS I18n )` — `upstream/libplasma/templates/plasma6-wallpaper-with-qml-extension/CMakeLists.txt:17`
- `find_package(KF6DBusAddons ${KF6_MIN_VERSION})` — `upstream/libplasma/CMakeLists.txt:101`
- `find_package(Plasma CONFIG REQUIRED)` — `upstream/libplasma/templates/plasma6-wallpaper-with-qml-extension/CMakeLists.txt:27`
- `find_package(Plasma REQUIRED)` — `upstream/libplasma/templates/cpp-plasmoid6/CMakeLists.txt:29`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/libplasma/CMakeLists.txt:74`
- `find_package(PlasmaWaylandProtocols 1.10.0 REQUIRED)` — `upstream/libplasma/CMakeLists.txt:68`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Quick Core )` — `upstream/libplasma/templates/cpp-plasmoid6/CMakeLists.txt:19`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED NO_MODULE COMPONENTS Quick Gui Qml Svg QuickControls2 DBus)` — `upstream/libplasma/CMakeLists.txt:46`
- `find_package(Qt6 CONFIG REQUIRED COMPONENTS Qml Gui Core )` — `upstream/libplasma/templates/plasma6-wallpaper-with-qml-extension/CMakeLists.txt:21`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/libplasma/CMakeLists.txt:48`
- `find_package(Qt6WaylandClient ${QT_MIN_VERSION} REQUIRED CONFIG)` — `upstream/libplasma/CMakeLists.txt:69`
- `find_package(Wayland 1.9 REQUIRED Client)` — `upstream/libplasma/CMakeLists.txt:70`
- `find_package(WaylandProtocols 1.46 REQUIRED)` — `upstream/libplasma/CMakeLists.txt:71`
- `find_package(gzip)` — `upstream/libplasma/src/desktoptheme/CMakeLists.txt:11`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `static bool check = QGuiApplication::platformName() == QLatin1String("wayland-org.kde.kwin.qpa");` — `upstream/libplasma/src/plasmaquick/dialog.cpp:152`
- `static bool insideKwin = QGuiApplication::platformName() == QLatin1String("wayland-org.kde.kwin.qpa");` — `upstream/libplasma/src/plasma/private/blureffectwatcher.cpp:54`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `ext_background_effect_manager_v1` — `upstream/libplasma/src/plasma/private/blureffectwatcher.cpp:16`
- `wl_surface` — `upstream/libplasma/src/plasmaquick/plasmashellwaylandintegration.cpp:98`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/libplasma/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:44`
