# spectacle

Pinned source v6.8.4 from annotated tag object `411f14acef2210e5c67209072366d849fc636c97`, which resolves to commit `1a3305b78c6cf490a0daa19ffc48036dee7585c4` in [the upstream repository](https://invent.kde.org/plasma/spectacle/-/tree/1a3305b78c6cf490a0daa19ffc48036dee7585c4).

Imported by `4cdecd6c90cdf7fbfa6693c02d181100997dadea` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `03c93eb9dcc82a1649f65e134c79daa6b280ac61`. Manifest entry `MANIFEST.md:78`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, GFDL-1.2-or-later, GPL-2.0-only, GPL-2.0-or-later, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-or-later, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:78`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/spectacle/CMakePresets.json.license:2`
- `CC0-1.0` — `upstream/spectacle/.flatpak-manifest.json.license:1`
- `GPL-2.0-only OR LGPL-2.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/spectacle/tests/FilenameTest.cpp:2`
- `GPL-2.0-or-later` — `upstream/spectacle/src/ShortcutActions.h:4`
- `LGPL-2.0-or-later` — `upstream/spectacle/src/Main.cpp:5`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/spectacle/src/Platforms/screencasting.h:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/spectacle/src/Main.cpp:46`
- `KDE Plasma` — `upstream/spectacle/src/Main.cpp:70`
- `KWin` — `upstream/spectacle/src/Main.cpp:70`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package( KF6 ${KF6_MIN_VERSION} REQUIRED CoreAddons WidgetsAddons DBusAddons Notifications Config I18n KIO WindowSystem GlobalAccel XmlGui GuiAddons)` — `upstream/spectacle/CMakeLists.txt:62`
- `find_package( Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core Concurrent Qml Quick QuickControls2 QuickTemplates2 Widgets DBus PrintSupport Test WaylandClient)` — `upstream/spectacle/CMakeLists.txt:43`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/spectacle/CMakeLists.txt:14`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/spectacle/CMakeLists.txt:107`
- `find_package(KF6Purpose)` — `upstream/spectacle/CMakeLists.txt:112`
- `find_package(KPipeWire)` — `upstream/spectacle/CMakeLists.txt:87`
- `find_package(KQuickImageEditor 0.7 REQUIRED COMPONENTS)` — `upstream/spectacle/CMakeLists.txt:96`
- `find_package(LayerShellQt REQUIRED)` — `upstream/spectacle/CMakeLists.txt:86`
- `find_package(PkgConfig REQUIRED)` — `upstream/spectacle/CMakeLists.txt:88`
- `find_package(PlasmaWaylandProtocols REQUIRED)` — `upstream/spectacle/CMakeLists.txt:85`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/spectacle/CMakeLists.txt:58`
- `find_package(Wayland REQUIRED COMPONENTS Client)` — `upstream/spectacle/CMakeLists.txt:84`
- `find_package(XCB REQUIRED COMPONENTS XFIXES IMAGE UTIL CURSOR RANDR)` — `upstream/spectacle/CMakeLists.txt:118`
- `pkg_check_modules(TESSERACT REQUIRED IMPORTED_TARGET tesseract)` — `upstream/spectacle/CMakeLists.txt:104`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QDBusMessage message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s,` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:195`
- `auto message = QDBusMessage::createMethodCall(u"org.kde.KWin.ScreenShot2"_s,` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:374`
- `if (error.name() == u"org.kde.KWin.Error.UserCancel"_s) {` — `upstream/spectacle/src/Platforms/VideoPlatformWayland.cpp:406`
- `if (reply.error().name() == u"org.kde.KWin.ScreenShot2.Error.Cancelled"_s) {` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:291`
- `message.setArguments({u"org.kde.KWin.ScreenShot2"_s, u"Version"_s});` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:378`
- `static const QString s_screenShotInterface = u"org.kde.KWin.ScreenShot2"_s;` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:42`
- `static const QString s_screenShotService = u"org.kde.KWin.ScreenShot2"_s;` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:40`
- `static const auto s_effectsInterface = u"org.kde.kwin.Effects"_s;` — `upstream/spectacle/src/ScreenShotEffect.cpp:19`
- `static const auto s_kwinService = u"org.kde.KWin"_s;` — `upstream/spectacle/src/ScreenShotEffect.cpp:17`
- `static const auto s_screenShot2Interface = u"org.kde.KWin.ScreenShot2"_s;` — `upstream/spectacle/src/ScreenShotEffect.cpp:23`
- `static const auto s_screenShot2Service = u"org.kde.KWin.ScreenShot2"_s;` — `upstream/spectacle/src/ScreenShotEffect.cpp:21`
- `u"org.kde.KWin"_s,` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:197`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/spectacle/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/spectacle/src/PlasmaVersion.cpp:25`
- `org.kde.KWin` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:195`
- `org.kde.KWin.ScreenShot2` — `upstream/spectacle/src/Platforms/ImagePlatformKWin.cpp:374`
- `org.kde.Spectacle` — `upstream/spectacle/src/Main.cpp:135`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:78`
