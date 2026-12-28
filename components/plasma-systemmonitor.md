# plasma-systemmonitor

Pinned source v6.8.4 from annotated tag object `3362be0c45b92626e162f118ed9a297eea0134c6`, which resolves to commit `66033bd02853b24f0c67054c07e923bdb467772a` in [the upstream repository](https://invent.kde.org/plasma/plasma-systemmonitor/-/tree/66033bd02853b24f0c67054c07e923bdb467772a).

Imported by `fcdcbcece42c90cc1cc90737281bb41039a30caf` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `c14acc57c599a82c8d8322f9c61b29fc7b791234`. Manifest entry `MANIFEST.md:65`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LGPL-3.0-or-later, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:65`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/plasma-systemmonitor/cmake/FindKSystemStats.cmake:1`
- `CC0-1.0` — `upstream/plasma-systemmonitor/ExtraDesktop.sh:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-systemmonitor/src/Main.qml:4`
- `LGPL-2.0-or-later` — `upstream/plasma-systemmonitor/src/faces/processtable/contents/ui/Config.qml:5`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-systemmonitor/autotests/TestPageManager.cpp:4`
- `LGPL-3.0-or-later` — `upstream/plasma-systemmonitor/logo.png.license:1`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-systemmonitor/src/Main.qml:160`
- `Plasma` — `upstream/plasma-systemmonitor/org.kde.plasma-systemmonitor.metainfo.xml:10`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-systemmonitor/CMakeLists.txt:12`
- `find_package(KF${QT_MAJOR_VERSION}KirigamiAddons 1.1.0 REQUIRED)` — `upstream/plasma-systemmonitor/CMakeLists.txt:55`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n Config Crash Service GlobalAccel KIO DBusAddons NewStuff ItemModels WindowSystem Package)` — `upstream/plasma-systemmonitor/CMakeLists.txt:30`
- `find_package(KF6Kirigami  ${KF6_MIN_VERSION})` — `upstream/plasma-systemmonitor/CMakeLists.txt:47`
- `find_package(KF6QuickCharts ${KF6_MIN_VERSION})` — `upstream/plasma-systemmonitor/CMakeLists.txt:51`
- `find_package(KSysGuard ${PROJECT_DEP_VERSION})` — `upstream/plasma-systemmonitor/CMakeLists.txt:31`
- `find_package(KSystemStats)` — `upstream/plasma-systemmonitor/CMakeLists.txt:37`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Quick Widgets DBus)` — `upstream/plasma-systemmonitor/CMakeLists.txt:29`
- `find_package(Qt6QuickControls2  ${QT_MIN_VERSION})` — `upstream/plasma-systemmonitor/CMakeLists.txt:43`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QStringLiteral("org.kde.KWin"),` — `upstream/plasma-systemmonitor/src/ToolsModel.cpp:103`
- `auto message = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-systemmonitor/src/ToolsModel.cpp:101`
- `if (QDBusConnection::sessionBus().interface()->isServiceRegistered(QStringLiteral("org.kde.KWin"))) {` — `upstream/plasma-systemmonitor/src/ToolsModel.cpp:33`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-systemmonitor/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.KWin` — `upstream/plasma-systemmonitor/src/ToolsModel.cpp:33`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:65`
