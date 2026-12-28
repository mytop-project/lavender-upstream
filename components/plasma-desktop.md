# plasma-desktop

Pinned source v6.8.4 from annotated tag object `b1fb62b506d8ae8d10bda0cd6ec61f9bcf8f3866`, which resolves to commit `01c1dbab35ac4c89d0235ef0420924f2c8b0f6ad` in [the upstream repository](https://invent.kde.org/plasma/plasma-desktop/-/tree/01c1dbab35ac4c89d0235ef0420924f2c8b0f6ad).

Imported by `271976b52bd88b8062fbaa780d350067c6487d46` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `dc31202f49f0254df7384563f6a837c1dbe6af7f`. Manifest entry `MANIFEST.md:53`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GFDL-1.2-or-later, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT, Unicode-DFS-2016. `MANIFEST.md:53`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-desktop/runners/keys/CMakeLists.txt:2`
- `BSD-3-Clause` — `upstream/plasma-desktop/appiumtests/CMakeLists.txt:2`
- `CC0-1.0` — `upstream/plasma-desktop/runners/keys/Messages.sh:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-desktop/emojier/emojierplugin.cpp:4`
- `GPL-2.0-or-later` — `upstream/plasma-desktop/knetattach/main.cpp:4`
- `LGPL-2.0-only` — `upstream/plasma-desktop/kcms/baloo/kcm.h:7`
- `LGPL-2.0-or-later` — `upstream/plasma-desktop/emojier/emojidict.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-desktop/kaccess/main.cpp:5`
- `LGPL-2.1-or-later` — `upstream/plasma-desktop/kcms/baloo/filteredfoldermodel.h:6`
- `MIT` — `upstream/plasma-desktop/appiumtests/emojiertest.py:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Breeze` — `upstream/plasma-desktop/sddm-theme/metadata.desktop:2`
- `KDE` — `upstream/plasma-desktop/org.kde.plasmashell.metainfo.xml:67`
- `KDE Plasma` — `upstream/plasma-desktop/org.kde.plasmashell.metainfo.xml:9`
- `KWin` — `upstream/plasma-desktop/kcms/access/kcmaccess.cpp:123`
- `Plasma` — `upstream/plasma-desktop/toolboxes/plasma-toolbox-paneltoolbox.desktop:2`
- `Plasma Desktop` — `upstream/plasma-desktop/applets/window-list/main.qml:358`
- `Plasma Workspace` — `upstream/plasma-desktop/kcms/keys/basemodel.cpp:194`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package (KF6GlobalAccel ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/kcms/recentFiles/CMakeLists.txt:7`
- `find_package (KF6KCMUtils ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/kcms/recentFiles/CMakeLists.txt:5`
- `find_package (KF6XmlGui ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/kcms/recentFiles/CMakeLists.txt:6`
- `find_package (PlasmaActivities ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/kcms/recentFiles/CMakeLists.txt:8`
- `find_package (Qt6 REQUIRED NO_MODULE COMPONENTS Core Quick Sql Qml DBus)` — `upstream/plasma-desktop/kcms/recentFiles/CMakeLists.txt:4`
- `find_package(AccountsQt6 ${ACCOUNTSQT_DEP_VERSION} CONFIG)` — `upstream/plasma-desktop/CMakeLists.txt:106`
- `find_package(Canberra)` — `upstream/plasma-desktop/CMakeLists.txt:154`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-desktop/CMakeLists.txt:17`
- `find_package(FontNotoColorEmoji)` — `upstream/plasma-desktop/CMakeLists.txt:325`
- `find_package(GLIB2)` — `upstream/plasma-desktop/CMakeLists.txt:236`
- `find_package(KAccounts6 20.04)` — `upstream/plasma-desktop/CMakeLists.txt:114`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Auth Crash Config I18n KCMUtils NewStuff KIO Notifications NotifyConfig Attica Runner GlobalAccel)` — `upstream/plasma-desktop/CMakeLists.txt:60`
- `find_package(KF6Baloo ${KF6_MIN_VERSION})` — `upstream/plasma-desktop/CMakeLists.txt:190`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/plasma-desktop/CMakeLists.txt:99`
- `find_package(KF6ItemModels CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:186`
- `find_package(KF6KDED CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:188`
- `find_package(KF6Kirigami ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-desktop/CMakeLists.txt:131`
- `find_package(KF6KirigamiAddons 1.0.0 CONFIG)` — `upstream/plasma-desktop/CMakeLists.txt:139`
- `find_package(KF6QQC2DesktopStyle ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-desktop/CMakeLists.txt:146`
- `find_package(KRunnerAppDBusInterface CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:185`
- `find_package(KSysGuard CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:187`
- `find_package(KWinDBusInterface CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:183`
- `find_package(LibKLookAndFeel ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:179`
- `find_package(LibKWorkspace ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:180`
- `find_package(LibNotificationManager ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:181`
- `find_package(LibTaskManager ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:182`
- `find_package(PackageKitQt6)` — `upstream/plasma-desktop/CMakeLists.txt:225`
- `find_package(PkgConfig REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:122`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:87`
- `find_package(Plasma5Support ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:86`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:89`
- `find_package(PlasmaActivitiesStats ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:90`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:88`
- `find_package(PolkitQt6-1 REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:91`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Quick QuickWidgets DBus Widgets Svg Concurrent Core5Compat ShaderTools Sql # kcms/activities )` — `upstream/plasma-desktop/CMakeLists.txt:42`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-desktop/CMakeLists.txt:54`
- `find_package(Qt6Test ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:94`
- `find_package(Qt6WaylandClient ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:57`
- `find_package(SDL2 2.0.16)` — `upstream/plasma-desktop/CMakeLists.txt:173`
- `find_package(ScreenSaverDBusInterface CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:184`
- `find_package(UDev)` — `upstream/plasma-desktop/CMakeLists.txt:205`
- `find_package(Wayland 1.2)` — `upstream/plasma-desktop/CMakeLists.txt:165`
- `find_package(WaylandProtocols 1.44)` — `upstream/plasma-desktop/CMakeLists.txt:159`
- `find_package(X11)` — `upstream/plasma-desktop/CMakeLists.txt:197`
- `find_package(XCB COMPONENTS XCB KEYSYMS)` — `upstream/plasma-desktop/applets/kimpanel/backend/ibus/CMakeLists.txt:3`
- `find_package(XCB REQUIRED COMPONENTS XCB)` — `upstream/plasma-desktop/CMakeLists.txt:213`
- `find_package(XdgUserDir)` — `upstream/plasma-desktop/CMakeLists.txt:318`
- `pkg_check_modules(GOBJECT gobject-2.0 IMPORTED_TARGET)` — `upstream/plasma-desktop/CMakeLists.txt:244`
- `pkg_check_modules(IBUS "ibus-1.0>=1.5.0" IMPORTED_TARGET)` — `upstream/plasma-desktop/CMakeLists.txt:243`
- `pkg_check_modules(LIBWACOM libwacom REQUIRED IMPORTED_TARGET)` — `upstream/plasma-desktop/CMakeLists.txt:170`
- `pkg_check_modules(SCIM scim IMPORTED_TARGET)` — `upstream/plasma-desktop/CMakeLists.txt:245`
- `pkg_check_modules(SignOnOAuth2 IMPORTED_TARGET signon-oauth2plugin)` — `upstream/plasma-desktop/CMakeLists.txt:123`
- `pkg_check_modules(XKBCommon REQUIRED IMPORTED_TARGET xkbcommon)` — `upstream/plasma-desktop/kcms/keyboard/tastenbrett/CMakeLists.txt:3`
- `pkg_check_modules(XKBREGISTRY xkbregistry REQUIRED IMPORTED_TARGET)` — `upstream/plasma-desktop/CMakeLists.txt:215`

## KWin dependency

Yes for the cited integration path. Its build, plugin or launch declaration names KWin directly.

- `QDBusConnection::sessionBus().connect(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/tablet/tabletsmodel.cpp:26`
- `QDBusMessage msg = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kaccess/kaccess.cpp:96`
- `QDBusMessage reconfigureMessage = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/access/kcmaccess.cpp:326`
- `QDBusMessage reloadMessage = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/access/kcmaccess.cpp:372`
- `QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/access/kcmaccess.cpp:318`
- `QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/access/kcmaccess.cpp:354`
- `QStringLiteral("org.kde.KWin.Effect.SystemBell1"),` — `upstream/plasma-desktop/kaccess/kaccess.cpp:98`
- `QStringLiteral("org.kde.KWin.InputDeviceManager"),` — `upstream/plasma-desktop/kcms/tablet/tabletsmodel.cpp:28`
- `QStringLiteral("org.kde.KWin.Plugins"),` — `upstream/plasma-desktop/kcms/gamecontroller/kcm.cpp:67`
- `QStringLiteral("org.kde.kwin.Effects"),` — `upstream/plasma-desktop/kcms/access/kcmaccess.cpp:320`
- `auto message = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/tablet/tabletsmodel.cpp:42`
- `find_package(KWinDBusInterface CONFIG REQUIRED)` — `upstream/plasma-desktop/CMakeLists.txt:183`
- `iface: "org.kde.KWin.DwellClicker"` — `upstream/plasma-desktop/applets/dwellclicker/main.qml:36`
- `m_iface = std::make_unique<OrgKdeKWinInputDeviceInterface>(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/libkwindevices/inputdevice.cpp:17`
- `m_interface = new OrgKdeKWinInterface(QStringLiteral("org.kde.KWin"), QStringLiteral("/KWin"), QDBusConnection::sessionBus(), this);` — `upstream/plasma-desktop/applets/showdesktop/showdesktop.cpp:14`
- `message << "org.kde.KWin.InputDeviceManager"` — `upstream/plasma-desktop/kcms/tablet/tabletsmodel.cpp:46`
- `message << QStringLiteral("org.kde.KWin.InputDevice");` — `upstream/plasma-desktop/kcms/touchpad/kwinwaylandtouchpad.cpp:34`
- `message = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-desktop/kcms/gamecontroller/kcm.cpp:65`
- `org::kde::KWin::InputDevice deviceIface{g_kwinService, g_kwinInputDevicePath + '/'_L1 + sysName, QDBusConnection::sessionBus()};` — `upstream/plasma-desktop/kcms/libkwindevices/devicesmodel.cpp:71`
- `service: "org.kde.KWin.DwellClicker"` — `upstream/plasma-desktop/applets/dwellclicker/main.qml:35`
- `static const QString s_kwinService = QStringLiteral("org.kde.KWin");` — `upstream/plasma-desktop/runners/kwin/kwin-runner.cpp:18`
- `static constexpr QLatin1String g_kwinInputDeviceManagerInterface{"org.kde.KWin.InputDeviceManager"};` — `upstream/plasma-desktop/kcms/libkwindevices/devicesmodel.cpp:27`
- `static constexpr QLatin1String g_kwinService{"org.kde.KWin"};` — `upstream/plasma-desktop/kcms/libkwindevices/devicesmodel.cpp:25`
- `watchedService: "org.kde.KWin.DwellClicker"` — `upstream/plasma-desktop/applets/dwellclicker/main.qml:26`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `zwp_tablet_manager_v2` — `upstream/plasma-desktop/kcms/tablet/tabletevents.cpp:172`
- `zwp_tablet_pad_dial_v2` — `upstream/plasma-desktop/kcms/tablet/tabletevents.cpp:14`
- `zwp_tablet_pad_group_v2` — `upstream/plasma-desktop/kcms/tablet/tabletevents.cpp:37`
- `zwp_tablet_pad_v2` — `upstream/plasma-desktop/kcms/tablet/tabletevents.cpp:60`
- `zwp_tablet_seat_v2` — `upstream/plasma-desktop/kcms/tablet/tabletevents.cpp:192`
- `zwp_tablet_tool_v2` — `upstream/plasma-desktop/kcms/tablet/tabletevents.cpp:100`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `com.canonical.Unity` — `upstream/plasma-desktop/applets/taskmanager/smartlauncherbackend.cpp:87`
- `org.freedesktop.DBus` — `upstream/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/app.cpp:275`
- `org.freedesktop.DBus.Error.Failed` — `upstream/plasma-desktop/applets/kimpanel/backend/ibus/ibus15/panel.cpp:24`
- `org.freedesktop.DBus.Properties` — `upstream/plasma-desktop/kcms/tablet/tabletsmodel.cpp:44`
- `org.freedesktop.IBus` — `upstream/plasma-desktop/applets/kimpanel/backend/ibus/launcher.cpp:51`
- `org.freedesktop.PackageKit` — `upstream/plasma-desktop/kcms/runners/plugininstaller/PackageKitJob.cpp:78`
- `org.freedesktop.login1.Manager` — `upstream/plasma-desktop/kcms/ksmserver/org.freedesktop.login1.Manager.xml:4`
- `org.freedesktop.systemd1` — `upstream/plasma-desktop/kded/screenreader/screenreader.cpp:27`
- `org.freedesktop.systemd1.Manager` — `upstream/plasma-desktop/kded/screenreader/screenreader.cpp:173`
- `org.freedesktop.timedate1` — `upstream/plasma-desktop/kcms/dateandtime/timedated1.xml:4`
- `org.kde.ActivityManager` — `upstream/plasma-desktop/kcms/activities/activityconfig.cpp:107`
- `org.kde.ActivityManager.Features` — `upstream/plasma-desktop/kcms/recentFiles/common/dbus/org.kde.ActivityManager.Features.xml:3`
- `org.kde.ActivityManager.ResourcesScoring` — `upstream/plasma-desktop/kcms/recentFiles/common/dbus/org.kde.ActivityManager.ResourceScoring.xml:3`
- `org.kde.KGlobalSettings` — `upstream/plasma-desktop/kcms/landingpage/landingpage.cpp:206`
- `org.kde.KWin` — `upstream/plasma-desktop/kaccess/kaccess.cpp:96`
- `org.kde.KWin.Effect.WindowView1` — `upstream/plasma-desktop/applets/taskmanager/qml/main.qml:125`
- `org.kde.KWin.HighlightWindow` — `upstream/plasma-desktop/applets/taskmanager/qml/main.qml:113`
- `org.kde.KWin.InputDevice` — `upstream/plasma-desktop/kcms/touchpad/kwinwaylandtouchpad.cpp:212`
- `org.kde.LogoutPrompt` — `upstream/plasma-desktop/kcms/workspaceoptions/workspaceoptions.cpp:98`
- `org.kde.SmoothScroll` — `upstream/plasma-desktop/kcms/workspaceoptions/workspaceoptions.cpp:89`
- `org.kde.baloo` — `upstream/plasma-desktop/kcms/baloo/kcm.cpp:88`
- `org.kde.baloo.main` — `upstream/plasma-desktop/kcms/baloo/kcm.cpp:88`
- `org.kde.impanel` — `upstream/plasma-desktop/applets/kimpanel/kimpanelagent.cpp:32`
- `org.kde.impanel.IBusPanelLauncher` — `upstream/plasma-desktop/applets/kimpanel/backend/ibus/launcher.cpp:30`
- `org.kde.impanel2` — `upstream/plasma-desktop/applets/kimpanel/org.kde.impanel.xml:20`
- `org.kde.kconfig.notify` — `upstream/plasma-desktop/kcms/workspaceoptions/workspaceoptions.cpp:75`
- `org.kde.kded6` — `upstream/plasma-desktop/kcms/kded/kcmkded.cpp:35`
- `org.kde.kglobalaccel` — `upstream/plasma-desktop/kcms/keys/keysdata.cpp:29`
- `org.kde.kglobalaccel.Component` — `upstream/plasma-desktop/runners/keys/keysrunner.cpp:151`
- `org.kde.kimpanel.inputmethod` — `upstream/plasma-desktop/applets/kimpanel/kimpanelagent.cpp:20`
- `org.kde.krunner` — `upstream/plasma-desktop/containments/desktop/plugins/folder/foldermodel.cpp:98`
- `org.kde.plasmashell` — `upstream/plasma-desktop/applets/pager/pagermodel.cpp:490`
- `org.kde.screenreader` — `upstream/plasma-desktop/kcms/access/kcmaccess.cpp:268`

## Disposition

`fork-now` — Desktop containment and settings form the visible Lavender shell surface. Review the installed desktop defaults and compositor-facing settings. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:53`
