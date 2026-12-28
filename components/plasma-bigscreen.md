# plasma-bigscreen

Pinned source v6.8.4 from annotated tag object `28b533fa42101671f507785feb5d49d055c0b9db`, which resolves to commit `9fdca7286160859344df0dd7ef8fea0b1ec4c034` in [the upstream repository](https://invent.kde.org/plasma/plasma-bigscreen/-/tree/9fdca7286160859344df0dd7ef8fea0b1ec4c034).

Imported by `57d08270a3822a15e85d2ec1d1fd1d7ad470ca5f` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `5d99353b924aae24ddfff1e578688b17718abdb0`. Manifest entry `MANIFEST.md:51`.

## SPDX evidence

Manifest license inventory: CC-BY-SA-4.0, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:51`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `CC-BY-SA-4.0` — `upstream/plasma-bigscreen/sounds/plasma-bigscreen/moving.wav.license:2`
- `CC0-1.0` — `upstream/plasma-bigscreen/logo.png.license:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-bigscreen/kded/CMakeLists.txt:2`
- `GPL-2.0-or-later` — `upstream/plasma-bigscreen/CMakeLists.txt:3`
- `LGPL-2.0-or-later` — `upstream/plasma-bigscreen/envmanager/main.cpp:2`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-bigscreen/kcms/bluetooth/devicesproxymodel.h:4`
- `MIT` — `upstream/plasma-bigscreen/org.kde.plasma.bigscreen.metainfo.xml:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-bigscreen/bin/plasma-bigscreen-wayland.desktop.cmake:56`
- `KDE Plasma` — `upstream/plasma-bigscreen/org.kde.plasma.bigscreen.metainfo.xml:9`
- `Plasma` — `upstream/plasma-bigscreen/org.kde.plasma.bigscreen.metainfo.xml:55`
- `Plasma Bigscreen` — `upstream/plasma-bigscreen/settingsapp/main.cpp:35`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-bigscreen/CMakeLists.txt:23`
- `find_package(KF6 ${KF_MIN_VERSION} REQUIRED COMPONENTS BluezQt Config ColorScheme I18n Kirigami KCMUtils GlobalAccel Notifications KIO WindowSystem Svg DBusAddons)` — `upstream/plasma-bigscreen/CMakeLists.txt:41`
- `find_package(KF6Screen CONFIG REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:57`
- `find_package(LibKWorkspace ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:62`
- `find_package(LibTaskManager REQUIRED)` — `upstream/plasma-bigscreen/containments/homescreen/plugin/CMakeLists.txt:33`
- `find_package(PkgConfig REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:79`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:58`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:59`
- `find_package(PlasmaActivitiesStats ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:60`
- `find_package(PlasmaWaylandProtocols REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:77`
- `find_package(QCoro6 ${QCORO_MIN_VERSION} REQUIRED COMPONENTS Core Quick Qml)` — `upstream/plasma-bigscreen/CMakeLists.txt:75`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Quick Core Qml DBus Network Multimedia WebEngineCore WebEngineQuick WaylandClient )` — `upstream/plasma-bigscreen/CMakeLists.txt:64`
- `find_package(SDL3 REQUIRED)` — `upstream/plasma-bigscreen/CMakeLists.txt:91`
- `find_package(Wayland REQUIRED COMPONENTS Client)` — `upstream/plasma-bigscreen/CMakeLists.txt:78`
- `pkg_check_modules(Libcec IMPORTED_TARGET libcec>=6)` — `upstream/plasma-bigscreen/CMakeLists.txt:87`
- `pkg_check_modules(SYSTEMD systemd)` — `upstream/plasma-bigscreen/CMakeLists.txt:81`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QDBusMessage message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/Effects"_s, u"org.kde.kwin.Effects"_s, method);` — `upstream/plasma-bigscreen/envmanager/settings.cpp:143`
- `QDBusMessage message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/Scripting"_s, u"org.kde.kwin.Scripting"_s, u"start"_s);` — `upstream/plasma-bigscreen/envmanager/settings.cpp:161`
- `QDBusMessage message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/Scripting"_s, u"org.kde.kwin.Scripting"_s, u"unloadScript"_s);` — `upstream/plasma-bigscreen/envmanager/settings.cpp:154`
- `QDBusMessage reconfigureMessage = QDBusMessage::createSignal("/KWin", "org.kde.KWin", "reconfigure");` — `upstream/plasma-bigscreen/envmanager/settings.cpp:165`
- `QDBusMessage reloadMessage = QDBusMessage::createSignal("/KWin", "org.kde.KWin", "reloadConfig");` — `upstream/plasma-bigscreen/envmanager/settings.cpp:131`
- `m_screenshotInterface = new OrgKdeKWinScreenShot2Interface(QStringLiteral("org.kde.KWin.ScreenShot2"),` — `upstream/plasma-bigscreen/components/bigscreenplugin/global.cpp:78`
- `org_kde_kwin_fake_input` — `upstream/plasma-bigscreen/inputhandler/org.kde.plasma.bigscreen.inputhandler.desktop.cmake:46`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `org_kde_kwin_fake_input` — `upstream/plasma-bigscreen/inputhandler/org.kde.plasma.bigscreen.inputhandler.desktop.cmake:46`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.impl.portal.PermissionStore` — `upstream/plasma-bigscreen/inputhandler/xdgremotedesktopsystem.cpp:58`
- `org.freedesktop.portal.Desktop` — `upstream/plasma-bigscreen/inputhandler/xdgremotedesktopsystem.cpp:37`
- `org.freedesktop.timedate1` — `upstream/plasma-bigscreen/kcms/bigscreen-settings/timedated1.xml:8`
- `org.kde.KWin` — `upstream/plasma-bigscreen/envmanager/settings.cpp:131`
- `org.kde.KWin.ScreenShot2` — `upstream/plasma-bigscreen/components/bigscreenplugin/dbus/org.kde.KWin.ScreenShot2.xml:16`
- `org.kde.LogoutPrompt` — `upstream/plasma-bigscreen/components/bigscreenplugin/global.cpp:86`
- `org.kde.biglauncher` — `upstream/plasma-bigscreen/kcms/wallpaper/wallpaper.cpp:23`
- `org.kde.kwin.Effects` — `upstream/plasma-bigscreen/envmanager/settings.cpp:143`
- `org.kde.kwin.Scripting` — `upstream/plasma-bigscreen/envmanager/settings.cpp:154`
- `org.kde.plasma.bigscreen.inputhandler` — `upstream/plasma-bigscreen/inputhandler/inputhandlerdbus.h:26`
- `org.kde.plasmashell` — `upstream/plasma-bigscreen/components/bigscreenplugin/global.cpp:158`

## Disposition

`fork-later` — Review adaptation of the proposed mobile and other shells (plasma-mobile fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:51`
