# plasma-integration

Pinned source v6.8.4 from annotated tag object `5b50acb3bbf2f6d9858e72e113b03b39a61b0316`, which resolves to commit `0414b9fec1cf06729a70618b10c3f723fb19047a` in [the upstream repository](https://invent.kde.org/plasma/plasma-integration/-/tree/0414b9fec1cf06729a70618b10c3f723fb19047a).

Imported by `11c57fcdcb87752ee545514cc67b27474ad1ceab` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `224586c2d7cc033a4990311f5820029aa4ebb851`. Manifest entry `MANIFEST.md:56`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-3.0-only, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL, LicenseRef-KFQF-Accepted-GPL, LicenseRef-Qt-Commercial. `MANIFEST.md:56`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-integration/cmake/modules/FindFontHack.cmake:2`
- `BSD-3-Clause` — `upstream/plasma-integration/cmake/modules/FindQt5ThemeSupport.cmake:37`
- `GPL-2.0-or-later` — `upstream/plasma-integration/qt6/src/platformtheme/kdeplatformcolordialoghelper.h:2`
- `LGPL-2.0-only` — `upstream/plasma-integration/qt5/src/platformtheme/kfontsettingsdata.h:6`
- `LGPL-2.0-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-integration/qt5/tests/qfiledialogtest.cpp:4`
- `LGPL-2.0-or-later` — `upstream/plasma-integration/qt5/tests/HoverEffectTest.qml:3`
- `LGPL-2.1-or-later` — `upstream/plasma-integration/qt5/tests/windowdecotest.cpp:5`
- `LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KFQF-Accepted-GPL OR LicenseRef-Qt-Commercial` — `upstream/plasma-integration/qt5/src/platformtheme/qdbusmenubar.cpp:6`
- `LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only` — `upstream/plasma-integration/qt6/src/platformtheme/qxdgdesktopportalfiledialog.cpp:2`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:56`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(Qt5PlatformSupport_LIBRARY NAMES Qt5PlatformSupport HINTS ${PKG_Qt5PlatformSupport_LIBRARY_DIRS} )` — `upstream/plasma-integration/cmake/modules/FindQt5PlatformSupport.cmake:60`
- `find_library(Qt5ThemeSupport_LIBRARY NAMES Qt5ThemeSupport HINTS ${PKG_Qt5ThemeSupport_LIBRARY_DIRS} )` — `upstream/plasma-integration/cmake/modules/FindQt5ThemeSupport.cmake:61`
- `find_package(ECM ${KF5_MIN_VERSION}  REQUIRED NO_MODULE)` — `upstream/plasma-integration/CMakeLists.txt:18`
- `find_package(FontHack)` — `upstream/plasma-integration/CMakeLists.txt:83`
- `find_package(FontNotoColorEmoji)` — `upstream/plasma-integration/CMakeLists.txt:77`
- `find_package(FontNotoSans)` — `upstream/plasma-integration/CMakeLists.txt:71`
- `find_package(KF5 ${KF5_MIN_VERSION} REQUIRED COMPONENTS Config GuiAddons I18n IconThemes KIO Notifications Wayland WindowSystem )` — `upstream/plasma-integration/qt5/CMakeLists.txt:19`
- `find_package(KF5ConfigWidgets ${KF5_MIN_VERSION} REQUIRED)` — `upstream/plasma-integration/qt5/CMakeLists.txt:35`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS ColorScheme Config GuiAddons I18n IconThemes KIO Notifications StatusNotifierItem WindowSystem )` — `upstream/plasma-integration/qt6/CMakeLists.txt:17`
- `find_package(PkgConfig)` — `upstream/plasma-integration/cmake/modules/FindQt5ThemeSupport.cmake:49`
- `find_package(PlasmaWaylandProtocols 1.6.0 CONFIG REQUIRED)` — `upstream/plasma-integration/CMakeLists.txt:37`
- `find_package(Qt5 ${QT5_MIN_VERSION} CONFIG REQUIRED Widgets DBus QuickControls2 WaylandClient)` — `upstream/plasma-integration/qt5/CMakeLists.txt:6`
- `find_package(Qt5Gui ${QT5_MIN_VERSION} CONFIG REQUIRED Private)` — `upstream/plasma-integration/qt5/CMakeLists.txt:7`
- `find_package(Qt5ThemeSupport REQUIRED)` — `upstream/plasma-integration/qt5/CMakeLists.txt:27`
- `find_package(Qt5X11Extras ${QT5_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-integration/qt5/CMakeLists.txt:11`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Widgets DBus QuickControls2 WaylandClient)` — `upstream/plasma-integration/qt6/CMakeLists.txt:6`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-integration/qt6/CMakeLists.txt:8`
- `find_package(QtWaylandScanner ${QT5_MIN_VERSION} REQUIRED)` — `upstream/plasma-integration/qt5/CMakeLists.txt:24`
- `find_package(Wayland 1.9 REQUIRED Client)` — `upstream/plasma-integration/CMakeLists.txt:36`
- `find_package(X11)` — `upstream/plasma-integration/CMakeLists.txt:61`
- `find_package(XCB COMPONENTS XCB)` — `upstream/plasma-integration/CMakeLists.txt:54`
- `find_package(XDGDesktopPortalKDE)` — `upstream/plasma-integration/CMakeLists.txt:89`
- `pkg_check_modules(PKG_Qt5PlatformSupport QUIET Qt5Gui)` — `upstream/plasma-integration/cmake/modules/FindQt5PlatformSupport.cmake:49`
- `pkg_check_modules(PKG_Qt5ThemeSupport QUIET Qt5Gui)` — `upstream/plasma-integration/cmake/modules/FindQt5ThemeSupport.cmake:50`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `if (platformName == QLatin1String("wayland-org.kde.kwin.qpa")) {` — `upstream/plasma-integration/qt5/src/platformtheme/qtquickrenderersettings.cpp:36`
- `org_kde_kwin_appmenu` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:41`
- `org_kde_kwin_appmenu_manager` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:23`
- `org_kde_kwin_server_decoration_palette` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:69`
- `org_kde_kwin_server_decoration_palette_manager` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:52`
- `org_kde_kwin_server_decoration_palette_manager_destroy` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:64`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `org_kde_kwin_appmenu` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:41`
- `org_kde_kwin_appmenu_manager` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:23`
- `org_kde_kwin_server_decoration_palette` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:69`
- `org_kde_kwin_server_decoration_palette_manager` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:52`
- `org_kde_kwin_server_decoration_palette_manager_destroy` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.cpp:64`
- `wl_surface` — `upstream/plasma-integration/qt5/src/platformtheme/kwaylandintegration.h:33`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `com.canonical.AppMenu.Registrar` — `upstream/plasma-integration/qt5/src/platformtheme/qdbusmenubar.cpp:17`
- `org.freedesktop.portal.Desktop` — `upstream/plasma-integration/qt5/src/platformtheme/khintssettings.cpp:477`
- `org.kde.StatusNotifierWatcher` — `upstream/plasma-integration/qt5/src/platformtheme/org.kde.StatusNotifierWatcher.xml:3`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:56`
