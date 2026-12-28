# plasma-mobile

Pinned source v6.8.4 from annotated tag object `7cd501e658b61ba155bcd95358613353442c9c50`, which resolves to commit `31aaf38d87cf34b01a59773b3a8fcb2da9a5efa0` in [the upstream repository](https://invent.kde.org/plasma/plasma-mobile/-/tree/31aaf38d87cf34b01a59773b3a8fcb2da9a5efa0).

Imported by `1f26a687f03485806b9cec9b6022f43c9f7739d4` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `54df7491fc1e8838f204394655497561f95fefdb`. Manifest entry `MANIFEST.md:59`.

## SPDX evidence

Manifest license inventory: Apache-2.0, BSD-2-Clause, CC-BY-SA-4.0, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:59`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `Apache-2.0` — `upstream/plasma-mobile/kded/autodetectapn/android/apns-full-conf.xml:5`
- `BSD-2-Clause` — `upstream/plasma-mobile/devices/CMakeLists.txt:2`
- `CC-BY-SA-4.0` — `upstream/plasma-mobile/kcms/navigation/ui/images/katie.png.license:3`
- `CC0-1.0` — `upstream/plasma-mobile/logo.png.license:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-mobile/kcms/info/info.h:4`
- `GPL-2.0-or-later` — `upstream/plasma-mobile/CMakeLists.txt:5`
- `GPL-2.0-or-later OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-mobile/kded/CMakeLists.txt:2`
- `GPL-3.0-only` — `upstream/plasma-mobile/components/mobileshell/qml/components/VelocityCalculator.qml:3`
- `GPL-3.0-or-later` — `upstream/plasma-mobile/components/hapticsplugin/dbus/org.sigxcpu.Feedback.xml:4`
- `LGPL-2.0-or-later` — `upstream/plasma-mobile/envmanager/main.cpp:2`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-mobile/quicksettings/screenshot/dbus/org.kde.KWin.ScreenShot2.xml:6`
- `LGPL-2.1-or-later` — `upstream/plasma-mobile/kwin/CMakeLists.txt:2`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-mobile/org.kde.plasma.mobileshell.metainfo.xml:48`
- `KDE Plasma` — `upstream/plasma-mobile/org.kde.plasma.mobileshell.metainfo.xml:13`
- `Plasma` — `upstream/plasma-mobile/org.kde.plasma.mobileshell.metainfo.xml:48`
- `Plasma Mobile` — `upstream/plasma-mobile/bin/plasma-mobile.desktop.cmake:9`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-mobile/CMakeLists.txt:22`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Auth)` — `upstream/plasma-mobile/CMakeLists.txt:119`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n GlobalAccel KIO Config DBusAddons ItemModels Service Notifications ModemManagerQt NetworkManagerQt KCMUtils Package)` — `upstream/plasma-mobile/CMakeLists.txt:63`
- `find_package(KF6Auth NO_MODULE)` — `upstream/plasma-mobile/quicksettings/flashlight/kauth/CMakeLists.txt:16`
- `find_package(KF6KirigamiAddons 0.6 REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:93`
- `find_package(KF6Screen CONFIG REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:83`
- `find_package(KPipeWire ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:85`
- `find_package(KWayland CONFIG REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:84`
- `find_package(KWin ${PROJECT_DEP_VERSION} REQUIRED COMPONENTS kwin )` — `upstream/plasma-mobile/CMakeLists.txt:96`
- `find_package(KWinDBusInterface)` — `upstream/plasma-mobile/CMakeLists.txt:113`
- `find_package(LayerShellQt REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:100`
- `find_package(LibKWorkspace CONFIG REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:110`
- `find_package(LibKWorkspace)` — `upstream/plasma-mobile/quicksettings/powermenu/CMakeLists.txt:4`
- `find_package(Libudev REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:111`
- `find_package(PkgConfig REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:87`
- `find_package(Plasma CONFIG REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:80`
- `find_package(PlasmaActivities CONFIG REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:82`
- `find_package(PlasmaQuick CONFIG REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:81`
- `find_package(PlasmaWaylandProtocols 1.8 CONFIG)` — `upstream/plasma-mobile/CMakeLists.txt:102`
- `find_package(QCoro6 REQUIRED COMPONENTS DBus Qml)` — `upstream/plasma-mobile/CMakeLists.txt:89`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core Qml Quick Gui WaylandClient )` — `upstream/plasma-mobile/CMakeLists.txt:51`
- `find_package(Qt6 REQUIRED COMPONENTS WaylandClientPrivate)` — `upstream/plasma-mobile/CMakeLists.txt:60`
- `find_package(Wayland REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:101`
- `find_package(XCB REQUIRED COMPONENTS XCB)` — `upstream/plasma-mobile/CMakeLists.txt:95`
- `find_package(epoxy REQUIRED)` — `upstream/plasma-mobile/CMakeLists.txt:94`

## KWin dependency

Yes for the upstream build. It requires KWin with the kwin component (`upstream/plasma-mobile/CMakeLists.txt:96`) and links the mobile task switcher effect against KWin::kwin (`upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/CMakeLists.txt:26`). The shell also uses compositor services for features such as Night Light and screenshots.

- `, m_ccInterface{new OrgKdeKWinNightLightInterface(QStringLiteral("org.kde.KWin.NightLight"),` — `upstream/plasma-mobile/quicksettings/nightcolor/nightcolorutil.cpp:11`
- `KWin::QuickSceneEffect *m_effect{nullptr};` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/mobiletaskswitchereffect.h:153`
- `KWin::kwin` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/CMakeLists.txt:26`
- `QDBusConnection::sessionBus().connect(QStringLiteral("org.kde.KWin.NightLight"),` — `upstream/plasma-mobile/quicksettings/nightcolor/nightcolorutil.cpp:23`
- `QDBusMessage message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/Effects"_s, u"org.kde.kwin.Effects"_s, method);` — `upstream/plasma-mobile/envmanager/settings.cpp:213`
- `QDBusMessage message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/Scripting"_s, u"org.kde.kwin.Scripting"_s, u"start"_s);` — `upstream/plasma-mobile/envmanager/settings.cpp:231`
- `QDBusMessage message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/Scripting"_s, u"org.kde.kwin.Scripting"_s, u"unloadScript"_s);` — `upstream/plasma-mobile/envmanager/settings.cpp:224`
- `QDBusMessage message = QDBusMessage::createSignal(QStringLiteral("/KWin"), QStringLiteral("org.kde.KWin"), QStringLiteral("reloadConfig"));` — `upstream/plasma-mobile/components/shellsettingsplugin/kwinsettings.cpp:68`
- `QDBusMessage reconfigureMessage = QDBusMessage::createSignal("/KWin", "org.kde.KWin", "reconfigure");` — `upstream/plasma-mobile/envmanager/settings.cpp:235`
- `QDBusMessage reloadMessage = QDBusMessage::createSignal("/KWin", "org.kde.KWin", "reloadConfig");` — `upstream/plasma-mobile/envmanager/settings.cpp:201`
- `Q_INVOKABLE void init(KWin::QuickSceneEffect *parent);` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/mobiletaskswitchereffect.h:71`
- `Q_INVOKABLE void updateWasInActiveTask(KWin::Window *window);` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/mobiletaskswitchereffect.h:80`
- `Q_PROPERTY(KWin::MobileTaskSwitcherState::Status status READ status WRITE setStatus NOTIFY statusChanged)` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/mobiletaskswitchereffect.h:51`
- `Q_PROPERTY(KWin::TaskModel *taskModel READ taskModel CONSTANT)` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/mobiletaskswitchereffect.h:56`
- `Q_PROPERTY(KWin::TaskModel *windowModel READ windowModel WRITE setWindowModel NOTIFY windowModelChanged)` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/taskfiltermodel.h:23`
- `find_package(KWin ${PROJECT_DEP_VERSION} REQUIRED COMPONENTS` — `upstream/plasma-mobile/CMakeLists.txt:96`
- `find_package(KWinDBusInterface)` — `upstream/plasma-mobile/CMakeLists.txt:113`
- `import org.kde.kwin` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/package/contents/ui/main.qml:6`
- `import org.kde.kwin 3.0 as KWinComponents` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/package/contents/ui/Task.qml:14`
- `import org.kde.kwin as KWinComponents` — `upstream/plasma-mobile/kwin/scripts/convergentwindows/contents/ui/main.qml:6`
- `m_screenshotInterface = new OrgKdeKWinScreenShot2Interface(QStringLiteral("org.kde.KWin.ScreenShot2"),` — `upstream/plasma-mobile/quicksettings/screenshot/screenshotutil.cpp:72`
- `void MobileTaskSwitcherState::init(KWin::QuickSceneEffect *parent)` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/mobiletaskswitchereffect.cpp:32`
- `void MobileTaskSwitcherState::updateWasInActiveTask(KWin::Window *window)` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/mobiletaskswitchereffect.cpp:104`
- `void setWindowModel(KWin::TaskModel *taskModel);` — `upstream/plasma-mobile/kwin/mobiletaskswitcher/plugin/taskfiltermodel.h:31`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `kde_lockscreen_overlay_v1` — `upstream/plasma-mobile/components/raiselockscreenplugin/raiselockscreen.cpp:16`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/plasma-mobile/components/rotationplugin/sensorproxy.cpp:15`
- `org.freedesktop.ScreenSaver` — `upstream/plasma-mobile/components/mobileshellstate/lockscreendbusclient.cpp:14`
- `org.freedesktop.timedate1` — `upstream/plasma-mobile/kcms/time/timedated1.xml:9`
- `org.kde.KWin` — `upstream/plasma-mobile/envmanager/settings.cpp:201`
- `org.kde.KWin.NightLight` — `upstream/plasma-mobile/quicksettings/nightcolor/nightcolorutil.cpp:23`
- `org.kde.KWin.ScreenShot2` — `upstream/plasma-mobile/quicksettings/screenshot/dbus/org.kde.KWin.ScreenShot2.xml:16`
- `org.kde.PlasmaShell` — `upstream/plasma-mobile/components/wallpaperimageplugin/wallpaperplugin.cpp:316`
- `org.kde.Solid.PowerManagement.Actions.BrightnessControl` — `upstream/plasma-mobile/components/screenbrightnessplugin/screenbrightnessutil.cpp:31`
- `org.kde.kcmshell_clock` — `upstream/plasma-mobile/kcms/time/timesettings.cpp:202`
- `org.kde.kglobalaccel` — `upstream/plasma-mobile/containments/taskpanel/taskpanel.cpp:27`
- `org.kde.kglobalaccel.Component` — `upstream/plasma-mobile/containments/taskpanel/taskpanel.cpp:27`
- `org.kde.kwin.Effects` — `upstream/plasma-mobile/envmanager/settings.cpp:213`
- `org.kde.kwin.Scripting` — `upstream/plasma-mobile/envmanager/settings.cpp:224`
- `org.kde.plasmashell` — `upstream/plasma-mobile/components/mobileshellstate/shelldbusobject.h:17`
- `org.kde.plasmashell.Waydroid` — `upstream/plasma-mobile/components/waydroidintegrationplugin/waydroiddbusobject.h:32`
- `org.kde.plasmashell.WaydroidApplication` — `upstream/plasma-mobile/components/waydroidintegrationplugin/waydroidapplicationdbusobject.h:26`
- `org.kde.plasmashellMobilePanels` — `upstream/plasma-mobile/components/mobileshellstate/panelsettingsdbusobjectmanager.h:40`
- `org.sigxcpu.Feedback` — `upstream/plasma-mobile/components/hapticsplugin/vibrationmanager.cpp:20`
- `org.sigxcpu.Feedback.Haptic` — `upstream/plasma-mobile/components/hapticsplugin/dbus/org.sigxcpu.Feedback.Haptic.xml:16`

## Disposition

`fork-now` — The current preview already carries a separate Mobile source pin. Review the shell integration and compositor-facing features before packaging. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:59`
