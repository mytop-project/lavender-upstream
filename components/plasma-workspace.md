# plasma-workspace

Pinned source v6.8.4 from annotated tag object `ed2d952a3cedcacf91967aefddbea859e81515ec`, which resolves to commit `11d97cc50dbfdbaead5b41d2145e26e1e4735d6f` in [the upstream repository](https://invent.kde.org/plasma/plasma-workspace/-/tree/11d97cc50dbfdbaead5b41d2145e26e1e4735d6f).

Imported by `c416d71ad63b52ed0170116d8b3926f3519a362d` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `d86d519f3c67a2d25094616d481f1c00e123eb49`. Manifest entry `MANIFEST.md:69`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, ISC, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LGPL-3.0-or-later, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:69`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-workspace/libkmpris/Messages.sh:3`
- `BSD-3-Clause` — `upstream/plasma-workspace/cmake/FindKIOFuse.cmake:2`
- `CC0-1.0` — `upstream/plasma-workspace/geotimezoned/Messages.sh:2`
- `GPL-2.0-only` — `upstream/plasma-workspace/kcms/style/kcmstyle.h:14`
- `GPL-2.0-only OR GPL-3.0-only` — `upstream/plasma-workspace/kcms/cursortheme/xcursor/thememodel.h:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-workspace/oom_notifier/decode.h:1`
- `GPL-2.0-or-later` — `upstream/plasma-workspace/shell/osd.h:4`
- `GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-workspace/applets/mediacontroller/CMakeLists.txt:2`
- `GPL-3.0-or-later` — `upstream/plasma-workspace/donationmessage/donationmessage.h:4`
- `ISC` — `upstream/plasma-workspace/libclock/alignedtimer_posix.cpp:5`
- `LGPL-2.0-only` — `upstream/plasma-workspace/soliduiserver/soliduiserver.h:5`
- `LGPL-2.0-only OR GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-workspace/kcms/notifications/soundthemeconfig.h:4`
- `LGPL-2.0-or-later` — `upstream/plasma-workspace/libclock/clock.h:3`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-workspace/kcms/kcms-common.cpp:4`
- `LGPL-2.1-or-later` — `upstream/plasma-workspace/c_ptr.h:4`
- `LGPL-3.0-or-later` — `upstream/plasma-workspace/kcms/region_language/ui/main.qml:4`
- `MIT` — `upstream/plasma-workspace/appmenu/appmenu.h:6`
- `None` — `upstream/plasma-workspace/kcms/colors/colorsapplicator.cpp:58`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-workspace/donationmessage/donationmessage.cpp:80`
- `KDE Plasma` — `upstream/plasma-workspace/shell/desktopview.cpp:206`
- `KWin` — `upstream/plasma-workspace/interactiveconsole/interactiveconsole.cpp:67`
- `Plasma` — `upstream/plasma-workspace/shell/main.cpp:126`
- `Plasma Desktop` — `upstream/plasma-workspace/kcms/lookandfeel/tool/lnftool.cpp:53`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(AppMenuGtk2Module_LIBRARY libappmenu-gtk-module.so PATH_SUFFIXES gtk-2.0/modules )` — `upstream/plasma-workspace/cmake/FindAppMenuGtkModule.cmake:16`
- `find_library(AppMenuGtk3Module_LIBRARY libappmenu-gtk-module.so PATH_SUFFIXES gtk-3.0/modules )` — `upstream/plasma-workspace/cmake/FindAppMenuGtkModule.cmake:21`
- `find_package(AccountsService "23.11.69")` — `upstream/plasma-workspace/CMakeLists.txt:55`
- `find_package(AppMenuGtkModule)` — `upstream/plasma-workspace/gmenu-dbusmenu-proxy/CMakeLists.txt:1`
- `find_package(AppStreamQt 1.0)` — `upstream/plasma-workspace/CMakeLists.txt:223`
- `find_package(Canberra)` — `upstream/plasma-workspace/CMakeLists.txt:139`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-workspace/CMakeLists.txt:20`
- `find_package(Fontconfig)` — `upstream/plasma-workspace/CMakeLists.txt:156`
- `find_package(Freetype)` — `upstream/plasma-workspace/CMakeLists.txt:150`
- `find_package(ICU COMPONENTS i18n uc)` — `upstream/plasma-workspace/CMakeLists.txt:328`
- `find_package(IsoCodes)` — `upstream/plasma-workspace/applets/digital-clock/plugin/CMakeLists.txt:3`
- `find_package(KExiv2Qt6)` — `upstream/plasma-workspace/CMakeLists.txt:338`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Archive Auth CoreAddons Crash DBusAddons Declarative GlobalAccel GuiAddons Holidays I18n IconThemes IdleTime ItemModels KCMUtils KDED KIO NewStuff Notifications Package Parts Prison Runner StatusNotifierItem Svg TextEditor TextWidgets Wallet ColorScheme OPTIONAL_COMPONENTS DocTools)` — `upstream/plasma-workspace/CMakeLists.txt:69`
- `find_package(KF6Baloo)` — `upstream/plasma-workspace/CMakeLists.txt:121`
- `find_package(KF6Kirigami ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-workspace/CMakeLists.txt:94`
- `find_package(KF6KirigamiAddons 0.10.0 CONFIG)` — `upstream/plasma-workspace/CMakeLists.txt:100`
- `find_package(KF6NetworkManagerQt ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:110`
- `find_package(KF6QuickCharts ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-workspace/CMakeLists.txt:113`
- `find_package(KF6Screen ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:85`
- `find_package(KF6UserFeedback)` — `upstream/plasma-workspace/CMakeLists.txt:119`
- `find_package(KIOExtras)` — `upstream/plasma-workspace/CMakeLists.txt:349`
- `find_package(KIOFuse)` — `upstream/plasma-workspace/CMakeLists.txt:355`
- `find_package(KNightTime ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:360`
- `find_package(KSysGuard ${PROJECT_DEP_VERSION} CONFIG)` — `upstream/plasma-workspace/CMakeLists.txt:80`
- `find_package(KWayland ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:77`
- `find_package(KWinDBusInterface CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:133`
- `find_package(LayerShellQt ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:86`
- `find_package(PackageKitQt6)` — `upstream/plasma-workspace/CMakeLists.txt:163`
- `find_package(PkgConfig QUIET)` — `upstream/plasma-workspace/cmake/FindAccountsService.cmake:4`
- `find_package(PkgConfig REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:45`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:75`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:78`
- `find_package(PlasmaActivitiesStats ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:79`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:76`
- `find_package(PlasmaWaylandProtocols 1.23.0 REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:215`
- `find_package(PolkitQt6-1)` — `upstream/plasma-workspace/CMakeLists.txt:319`
- `find_package(QCoro6 REQUIRED COMPONENTS Core)` — `upstream/plasma-workspace/CMakeLists.txt:68`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Concurrent DBus Location Network Positioning Quick QuickWidgets ShaderTools Sql Svg Widgets)` — `upstream/plasma-workspace/CMakeLists.txt:61`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS PrintSupport)` — `upstream/plasma-workspace/CMakeLists.txt:220`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Test QuickTest)` — `upstream/plasma-workspace/CMakeLists.txt:90`
- `find_package(Qt6 REQUIRED CONFIG COMPONENTS WaylandCompositor)` — `upstream/plasma-workspace/CMakeLists.txt:91`
- `find_package(Qt6GuiPrivate ${REQUIRED_QT_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-workspace/CMakeLists.txt:65`
- `find_package(Qt6Test ${QT_MIN_VERSION} CONFIG QUIET)` — `upstream/plasma-workspace/libtaskmanager/CMakeLists.txt:51`
- `find_package(Qt6Test ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-workspace/libklookandfeel/CMakeLists.txt:5`
- `find_package(Qt6WaylandClient COMPONENTS Private)` — `upstream/plasma-workspace/CMakeLists.txt:214`
- `find_package(Qt6WaylandClientPrivate ${REQUIRED_QT_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-workspace/CMakeLists.txt:66`
- `find_package(ScreenSaverDBusInterface CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:134`
- `find_package(UDev REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:232`
- `find_package(Union ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:362`
- `find_package(Wayland REQUIRED COMPONENTS Client Server)` — `upstream/plasma-workspace/CMakeLists.txt:216`
- `find_package(X11)` — `upstream/plasma-workspace/CMakeLists.txt:174`
- `find_package(XCB MODULE REQUIRED COMPONENTS AUX XCB CURSOR RANDR IMAGE)` — `upstream/plasma-workspace/CMakeLists.txt:198`
- `find_package(XCB REQUIRED COMPONENTS XCB )` — `upstream/plasma-workspace/gmenu-dbusmenu-proxy/CMakeLists.txt:8`
- `find_package(XCB REQUIRED COMPONENTS XCB XFIXES DAMAGE COMPOSITE RANDR SHM UTIL IMAGE ICCCM )` — `upstream/plasma-workspace/xembed-sni-proxy/CMakeLists.txt:1`
- `find_package(ZLIB)` — `upstream/plasma-workspace/CMakeLists.txt:144`
- `pkg_check_modules(DBus dbus-1 REQUIRED IMPORTED_TARGET)` — `upstream/plasma-workspace/CMakeLists.txt:131`
- `pkg_check_modules(Flatpak IMPORTED_TARGET flatpak>=0.11.8)` — `upstream/plasma-workspace/CMakeLists.txt:46`
- `pkg_check_modules(JOURNALD "libsystemd" REQUIRED)` — `upstream/plasma-workspace/kcms/autostart/CMakeLists.txt:4`
- `pkg_check_modules(PipeWire QUIET IMPORTED_TARGET libpipewire-0.3)` — `upstream/plasma-workspace/CMakeLists.txt:47`
- `pkg_check_modules(QALCULATE libqalculate>2.0 IMPORTED_TARGET)` — `upstream/plasma-workspace/CMakeLists.txt:127`
- `pkg_check_modules(SYSTEMD "systemd")` — `upstream/plasma-workspace/CMakeLists.txt:137`
- `pkg_check_modules(XKBCommon REQUIRED IMPORTED_TARGET xkbcommon)` — `upstream/plasma-workspace/appmenu/CMakeLists.txt:44`
- `pkg_check_modules(accountsservice QUIET IMPORTED_TARGET GLOBAL accountsservice)` — `upstream/plasma-workspace/cmake/FindAccountsService.cmake:5`
- `pkg_check_modules(libxcrypt libxcrypt>=4)` — `upstream/plasma-workspace/CMakeLists.txt:208`

## KWin dependency

Yes for the upstream Wayland session. Its systemd target requires and binds to plasma-kwin_wayland.service (`upstream/plasma-workspace/startkde/systemd/plasma-workspace-wayland.target:3`). The CMake dependency on KWinDBusInterface is separately required (`upstream/plasma-workspace/CMakeLists.txt:133`). These are upstream launch and build paths. The Lavender preview uses a separate launch path.

- `, m_kwinInterface(new OrgKdeKWinSessionInterface(QStringLiteral("org.kde.KWin"), QStringLiteral("/Session"), QDBusConnection::sessionBus(), this))` — `upstream/plasma-workspace/ksmserver/server.cpp:510`
- `: OrgKdeKwinVirtualKeyboardInterface(QStringLiteral("org.kde.KWin"), QStringLiteral("/VirtualKeyboard"), QDBusConnection::sessionBus())` — `upstream/plasma-workspace/components/keyboardlayout/virtualkeyboard.cpp:13`
- `OrgKdeKWinSessionInterface kwinInterface(QStringLiteral("org.kde.KWin"), QStringLiteral("/Session"), QDBusConnection::sessionBus());` — `upstream/plasma-workspace/startkde/plasma-shutdown/shutdown.cpp:103`
- `QDBusMessage message = QDBusMessage::createSignal(QStringLiteral("/KWin"), QStringLiteral("org.kde.KWin"), QStringLiteral("reloadConfig"));` — `upstream/plasma-workspace/libklookandfeel/klookandfeelmanager.cpp:558`
- `QDBusMessage msg = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-workspace/libtaskmanager/virtualdesktopinfo.cpp:89`
- `QStringLiteral("org.kde.KWin.BlendChanges"),` — `upstream/plasma-workspace/libklookandfeel/klookandfeelmanager.cpp:402`
- `QStringLiteral("org.kde.KWin.VirtualDesktopManager"),` — `upstream/plasma-workspace/libtaskmanager/virtualdesktopinfo.cpp:80`
- `auto message = QDBusMessage::createMethodCall(u"org.kde.KWin"_s, u"/KWin"_s, u"org.kde.KWin"_s, u"activeOutputName"_s);` — `upstream/plasma-workspace/krunner/view.cpp:162`
- `auto message = QDBusMessage::createMethodCall(u"org.kde.KWin.NightLight"_s, u"/org/kde/KWin/NightLight"_s, u"org.kde.KWin.NightLight"_s, u"preview"_s);` — `upstream/plasma-workspace/kcms/nightlight/kcm.cpp:52`
- `auto message = QDBusMessage::createMethodCall(u"org.kde.KWin.NightLight"_s, u"/org/kde/KWin/NightLight"_s, u"org.kde.KWin.NightLight"_s, u"stopPreview"_s);` — `upstream/plasma-workspace/kcms/nightlight/kcm.cpp:59`
- `auto msg = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-workspace/libklookandfeel/klookandfeelmanager.cpp:400`
- `const bool connection = QDBusConnection::sessionBus().connect(QStringLiteral("org.kde.KWin"),` — `upstream/plasma-workspace/libtaskmanager/virtualdesktopinfo.cpp:78`
- `find_package(KWinDBusInterface CONFIG REQUIRED)` — `upstream/plasma-workspace/CMakeLists.txt:133`
- `kde_lockscreen_overlay_v1` — `upstream/plasma-workspace/shell/org.kde.plasmashell.desktop.cmake:54`
- `kde_output_device_mode_v2` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:116`
- `kde_output_device_registry_v2` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:126`
- `kde_output_device_v2` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:78`
- `kde_output_order_v1` — `upstream/plasma-workspace/libkworkspace/outputorderwatcher.cpp:18`
- `kde_screen_edge_manager_v1` — `upstream/plasma-workspace/shell/autohidescreenedge.cpp:23`
- `msg.setArguments({QStringLiteral("org.kde.KWin.VirtualDesktopManager"), QStringLiteral("navigationWrappingAround")});` — `upstream/plasma-workspace/libtaskmanager/virtualdesktopinfo.cpp:93`
- `org_kde_kwin_keystate` — `upstream/plasma-workspace/shell/org.kde.plasmashell.desktop.cmake:54`
- `qCWarning(TASKMANAGER_DEBUG) << "Could not connect to org.kde.KWin.VirtualDesktopManager.navigationWrappingAroundChanged signal";` — `upstream/plasma-workspace/libtaskmanager/virtualdesktopinfo.cpp:85`
- `static const QString s_kwinService = QStringLiteral("org.kde.KWin");` — `upstream/plasma-workspace/interactiveconsole/interactiveconsole.cpp:53`
- `watchedService: "org.kde.KWin.Effect.WindowView1"` — `upstream/plasma-workspace/components/dbus/dbusservicewatcher.h:40`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `kde_auto_hide_screen_edge_v1` — `upstream/plasma-workspace/shell/autohidescreenedge.cpp:42`
- `kde_lockscreen_overlay_v1` — `upstream/plasma-workspace/shell/org.kde.plasmashell.desktop.cmake:54`
- `kde_output_device_mode_v2` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:116`
- `kde_output_device_registry_v2` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:126`
- `kde_output_device_registry_v2_destroy` — `upstream/plasma-workspace/devicenotifications/devicenotifications.cpp:282`
- `kde_output_device_registry_v2_finished` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:141`
- `kde_output_device_registry_v2_output` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:142`
- `kde_output_device_v2` — `upstream/plasma-workspace/devicenotifications/devicenotifications.h:78`
- `kde_output_order_v1` — `upstream/plasma-workspace/libkworkspace/outputorderwatcher.cpp:18`
- `kde_screen_edge_manager_v1` — `upstream/plasma-workspace/shell/autohidescreenedge.cpp:23`
- `org_kde_kwin_keystate` — `upstream/plasma-workspace/shell/org.kde.plasmashell.desktop.cmake:54`
- `wl_display` — `upstream/plasma-workspace/devicenotifications/devicenotifications.cpp:444`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `com.canonical.AppMenu.Registrar` — `upstream/plasma-workspace/appmenu/menuimporter.cpp:19`
- `com.canonical.dbusmenu` — `upstream/plasma-workspace/appmenu/appmenu.cpp:76`
- `net.reactivated.Fprint` — `upstream/plasma-workspace/kcms/users/src/fprintdevice.cpp:14`
- `net.reactivated.Fprint.Device` — `upstream/plasma-workspace/kcms/users/src/fprintdevice.cpp:78`
- `net.reactivated.Fprint.Manager` — `upstream/plasma-workspace/kcms/users/src/net.reactivated.Fprint.Manager.xml:7`
- `org.foo.bar` — `upstream/plasma-workspace/components/dbus/dbusconnection.h:171`
- `org.freedesktop.Accounts` — `upstream/plasma-workspace/kcms/region_language/kcmregionandlang.cpp:154`
- `org.freedesktop.Accounts.User` — `upstream/plasma-workspace/kcms/users/src/org.freedesktop.Accounts.User.xml:5`
- `org.freedesktop.Application` — `upstream/plasma-workspace/libnotificationmanager/portal_p.cpp:113`
- `org.freedesktop.ConsoleKit` — `upstream/plasma-workspace/libkworkspace/kdisplaymanager.cpp:192`
- `org.freedesktop.DBus.GLib.Async` — `upstream/plasma-workspace/kcms/users/src/org.freedesktop.Accounts.xml:7`
- `org.freedesktop.DBus.GLib.CSymbol` — `upstream/plasma-workspace/kcms/users/src/org.freedesktop.Accounts.User.xml:24`
- `org.freedesktop.DBus.Introspectable` — `upstream/plasma-workspace/components/dbus/dbusproperties.cpp:63`
- `org.freedesktop.DBus.Properties` — `upstream/plasma-workspace/oom_notifier/module.cpp:121`
- `org.freedesktop.DisplayManager` — `upstream/plasma-workspace/libkworkspace/kdisplaymanager.cpp:257`
- `org.freedesktop.Notifications` — `upstream/plasma-workspace/libnotificationmanager/watchednotificationsmodel.cpp:53`
- `org.freedesktop.PowerManagement` — `upstream/plasma-workspace/components/batterycontrol/batterycontrol.cpp:146`
- `org.freedesktop.ScreenSaver` — `upstream/plasma-workspace/libkworkspace/kdisplaymanager.cpp:839`
- `org.freedesktop.UPower.PowerProfiles` — `upstream/plasma-workspace/components/dbus/dbusconnection.h:163`
- `org.freedesktop.background.Monitor` — `upstream/plasma-workspace/applets/systemtray/systemtraymodel.cpp:480`
- `org.freedesktop.impl.portal.Notification` — `upstream/plasma-workspace/libnotificationmanager/dbus/org.freedesktop.impl.portal.Notification.xml:8`
- `org.freedesktop.impl.portal.desktop.plasmanotify` — `upstream/plasma-workspace/libnotificationmanager/portal_p.cpp:71`
- `org.freedesktop.login1` — `upstream/plasma-workspace/libkworkspace/login1_manager_interface.cpp:26`
- `org.freedesktop.portal.Desktop` — `upstream/plasma-workspace/kcms/lookandfeel/screenshotmaker.cpp:18`
- `org.freedesktop.systemd1` — `upstream/plasma-workspace/oom_notifier/module.cpp:119`
- `org.freedesktop.systemd1.Manager` — `upstream/plasma-workspace/kcms/autostart/autostartmodel.cpp:101`
- `org.freedesktop.timedate1` — `upstream/plasma-workspace/geotimezoned/org.freedesktop.timedated1.xml:11`
- `org.gnome.DisplayManager` — `upstream/plasma-workspace/libkworkspace/kdisplaymanager.cpp:245`
- `org.gtk.Actions` — `upstream/plasma-workspace/gmenu-dbusmenu-proxy/org.gtk.Actions.xml:4`
- `org.gtk.Menus` — `upstream/plasma-workspace/gmenu-dbusmenu-proxy/org.gtk.Menus.xml:4`
- `org.kde.ActivityManager` — `upstream/plasma-workspace/applets/kicker/rootmodel.cpp:648`
- `org.kde.GtkConfig` — `upstream/plasma-workspace/kcms/style/gtkpage.cpp:20`
- `org.kde.JobViewServer` — `upstream/plasma-workspace/libnotificationmanager/jobsmodel_p.cpp:79`
- `org.kde.JobViewServerV2` — `upstream/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewServerV2.xml:4`
- `org.kde.JobViewV2` — `upstream/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewV2.xml:4`
- `org.kde.JobViewV3` — `upstream/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewV3.xml:4`
- `org.kde.KDEPlatformTheme` — `upstream/plasma-workspace/libklookandfeel/klookandfeelmanager.cpp:523`
- `org.kde.KGlobalSettings` — `upstream/plasma-workspace/kcms/kcms-common.cpp:12`
- `org.kde.KSMServerInterface` — `upstream/plasma-workspace/ksmserver/org.kde.KSMServerInterface.xml:3`
- `org.kde.KSplash` — `upstream/plasma-workspace/ksmserver/server.cpp:623`
- `org.kde.KTimeZoned` — `upstream/plasma-workspace/ktimezoned/ktimezoned.cpp:106`
- `org.kde.KUriFilterPlugin` — `upstream/plasma-workspace/runners/webshortcuts/webshortcutrunner.cpp:34`
- `org.kde.KWin` — `upstream/plasma-workspace/krunner/view.cpp:162`
- `org.kde.KWin.Effect.WindowView1` — `upstream/plasma-workspace/components/dbus/dbusservicewatcher.h:40`
- `org.kde.KWin.NightLight` — `upstream/plasma-workspace/kcms/nightlight/kcm.cpp:52`
- `org.kde.KWin.Session` — `upstream/plasma-workspace/ksmserver/org.kde.KWin.Session.xml:4`
- `org.kde.KWinWrapper` — `upstream/plasma-workspace/startkde/startplasma.cpp:708`
- `org.kde.KeyboardLayouts` — `upstream/plasma-workspace/components/keyboardlayout/org.kde.KeyboardLayouts.xml:4`
- `org.kde.KeyboardLayouts.xml` — `upstream/plasma-workspace/components/keyboardlayout/CMakeLists.txt:6`
- `org.kde.LogoutPrompt` — `upstream/plasma-workspace/logout-greeter/greeter.cpp:35`
- `org.kde.NotificationManager` — `upstream/plasma-workspace/libnotificationmanager/dbus/org.kde.notificationmanager.xml:3`
- `org.kde.NotificationWatcher` — `upstream/plasma-workspace/libnotificationmanager/watchednotificationsmodel.cpp:58`
- `org.kde.PlasmaShell` — `upstream/plasma-workspace/kcms/colors/colors.cpp:489`
- `org.kde.Shutdown` — `upstream/plasma-workspace/startkde/startplasma.cpp:709`
- `org.kde.Startup` — `upstream/plasma-workspace/startkde/plasma-session/startup.cpp:137`
- `org.kde.StatusNotifierHost-` — `upstream/plasma-workspace/applets/systemtray/statusnotifieritemhost.cpp:57`
- `org.kde.StatusNotifierItem` — `upstream/plasma-workspace/xembed-sni-proxy/org.kde.StatusNotifierItem.xml:5`
- `org.kde.StatusNotifierWatcher` — `upstream/plasma-workspace/statusnotifierwatcher/statusnotifierwatcher.json:127`
- `org.kde.dolphin` — `upstream/plasma-workspace/libnotificationmanager/dbus/org.kde.JobViewServerV2.xml:6`
- `org.kde.fontinst` — `upstream/plasma-workspace/kcms/kfontinst/dbus/FontInst.h:27`
- `org.kde.fontinst.manage` — `upstream/plasma-workspace/kcms/kfontinst/dbus/FontInst.cpp:865`
- `org.kde.kappmenu` — `upstream/plasma-workspace/appmenu/appmenu_dbus.cpp:27`
- `org.kde.kappmenuview` — `upstream/plasma-workspace/appmenu/appmenu.cpp:68`
- `org.kde.kded6` — `upstream/plasma-workspace/freespacenotifier/module.cpp:158`
- `org.kde.keyboard` — `upstream/plasma-workspace/components/keyboardlayout/keyboardlayout.cpp:34`
- `org.kde.klauncher5` — `upstream/plasma-workspace/kcms/componentchooser/kcm_componentchooser.cpp:192`
- `org.kde.klipper` — `upstream/plasma-workspace/klipper/klipper.cpp:59`
- `org.kde.knotification` — `upstream/plasma-workspace/kcms/notifications/sourcesmodel.cpp:444`
- `org.kde.krunner` — `upstream/plasma-workspace/shell/desktopview.cpp:396`
- `org.kde.krunner.App` — `upstream/plasma-workspace/krunner/dbus/org.kde.krunner.App.xml:3`
- `org.kde.krunner1` — `upstream/plasma-workspace/runners/baloo/org.kde.krunner1.xml:10`
- `org.kde.krunner1.xml` — `upstream/plasma-workspace/runners/baloo/CMakeLists.txt:9`
- `org.kde.ksmserver` — `upstream/plasma-workspace/startkde/plasma-session/startup.cpp:218`
- `org.kde.kuiserver` — `upstream/plasma-workspace/libnotificationmanager/jobsmodel_p.cpp:80`
- `org.kde.localegenhelper` — `upstream/plasma-workspace/kcms/region_language/localegeneratorglibc.cpp:14`
- `org.kde.osdService` — `upstream/plasma-workspace/geotimezoned/geotimezonemodule.cpp:199`
- `org.kde.plasma.gmenu_dbusmenu_proxy` — `upstream/plasma-workspace/gmenu-dbusmenu-proxy/menuproxy.cpp:39`
- `org.kde.plasmashell` — `upstream/plasma-workspace/libkmpris/playercontainer.cpp:454`
- `org.kde.plasmashell.accentColor` — `upstream/plasma-workspace/shell/desktopview.cpp:584`
- `org.kde.runners.baloo` — `upstream/plasma-workspace/runners/baloo/baloosearchrunner.cpp:60`
- `org.kde.secretprompter` — `upstream/plasma-workspace/ksecretprompter/src/org.kde.secretprompter.xml:16`
- `org.kde.secretprompter.request` — `upstream/plasma-workspace/ksecretprompter/src/promptcontext.cpp:32`
- `org.mpris.MediaPlayer2` — `upstream/plasma-workspace/libkmpris/playercontainer.cpp:327`
- `org.mpris.MediaPlayer2.Player` — `upstream/plasma-workspace/libkmpris/playercontainer.cpp:207`
- `org.mpris.MediaPlayer2.TrackList` — `upstream/plasma-workspace/libkmpris/playercontainer.cpp:710`
- `org.qtproject.QtDBus.QtTypeName` — `upstream/plasma-workspace/xembed-sni-proxy/org.kde.StatusNotifierItem.xml:17`

## Disposition

`fork-now` — The parallel-install preview already uses a separately packaged shell. Audit the session entry, shell and integrations against Carabiner. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:69`
