# powerdevil

Pinned source v6.8.4 from annotated tag object `da5ca82699225ee6262348561beb77b967b0b602`, which resolves to commit `a6d85e064d7351bd89dbc19b23a49645942cee60` in [the upstream repository](https://invent.kde.org/plasma/powerdevil/-/tree/a6d85e064d7351bd89dbc19b23a49645942cee60).

Imported by `a3a93f9a33cc0ae1b1c5e76e41050aa9a6469422` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `295c0b317d244a74fe366ce8280cda6f52d44b4e`. Manifest entry `MANIFEST.md:74`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:74`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/powerdevil/applets/CMakeLists.txt:2`
- `BSD-3-Clause` — `upstream/powerdevil/cmake/FindLibcap.cmake:16`
- `CC0-1.0` — `upstream/powerdevil/PowerDevilGlobalSettings.kcfgc:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/powerdevil/kcm_mobile/mobilepower.h:1`
- `GPL-2.0-or-later` — `upstream/powerdevil/kcm/PowerKCM.h:4`
- `GPL-3.0-or-later` — `upstream/powerdevil/daemon/dbus/net.hadess.PowerProfiles.xml.license:2`
- `LGPL-2.0-only` — `upstream/powerdevil/daemon/discretegpuhelper.h:4`
- `LGPL-2.0-or-later` — `upstream/powerdevil/autotests/tst_batteryitem.qml:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/powerdevil/kcm/SleepModeModel.h:4`
- `LGPL-2.1-or-later` — `upstream/powerdevil/daemon/upowerdevice.h:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/powerdevil/daemon/powerdevilapp.cpp:102`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(LIBDDCUTIL_LIBRARY NAMES libddcutil.so HINTS ${PC_LIBDDCUTIL_LIBDIR} ${PC_LIBDDCUTIL_LIBRARY_DIRS} )` — `upstream/powerdevil/cmake/FindDDCUtil.cmake:19`
- `find_library(Libcap_LIBRARIES NAMES cap DOC "The cap (capabilities)` — `upstream/powerdevil/cmake/FindLibcap.cmake:20`
- `find_package(DDCUtil)` — `upstream/powerdevil/CMakeLists.txt:68`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/powerdevil/CMakeLists.txt:13`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Auth Config Crash DBusAddons I18n IdleTime ItemModels GlobalAccel KIO Kirigami KCMUtils Notifications)` — `upstream/powerdevil/CMakeLists.txt:37`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/powerdevil/CMakeLists.txt:62`
- `find_package(KF6Screen CONFIG REQUIRED)` — `upstream/powerdevil/CMakeLists.txt:57`
- `find_package(LibKWorkspace ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/powerdevil/CMakeLists.txt:58`
- `find_package(PkgConfig)` — `upstream/powerdevil/cmake/FindDDCUtil.cmake:12`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/powerdevil/CMakeLists.txt:55`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/powerdevil/CMakeLists.txt:56`
- `find_package(PlasmaWaylandProtocols 1.22 REQUIRED)` — `upstream/powerdevil/CMakeLists.txt:79`
- `find_package(QCoro6 REQUIRED COMPONENTS Core DBus)` — `upstream/powerdevil/CMakeLists.txt:36`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS QuickTest)` — `upstream/powerdevil/CMakeLists.txt:33`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Widgets DBus)` — `upstream/powerdevil/CMakeLists.txt:30`
- `find_package(Qt6WaylandClient COMPONENTS Private)` — `upstream/powerdevil/CMakeLists.txt:78`
- `find_package(UDev REQUIRED)` — `upstream/powerdevil/CMakeLists.txt:60`
- `find_package(Wayland REQUIRED COMPONENTS Client)` — `upstream/powerdevil/CMakeLists.txt:80`
- `pkg_check_modules(PC_LIBDDCUTIL QUIET ddcutil)` — `upstream/powerdevil/cmake/FindDDCUtil.cmake:13`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `iface: "org.kde.KWin.NightLight"` — `upstream/powerdevil/applets/brightness/NightLightItem.qml:39`
- `service: "org.kde.KWin.NightLight"` — `upstream/powerdevil/applets/brightness/NightLightItem.qml:37`
- `static const QString s_interface = QStringLiteral("org.kde.KWin.NightLight");` — `upstream/powerdevil/applets/brightness/plugin/nightlightinhibitor.cpp:23`
- `static const QString s_serviceName = QStringLiteral("org.kde.KWin.NightLight");` — `upstream/powerdevil/applets/brightness/plugin/nightlightinhibitor.cpp:21`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `kde_external_brightness_device_v1` — `upstream/powerdevil/daemon/controllers/externalbrightnesscontrol.h:15`
- `kde_external_brightness_v1` — `upstream/powerdevil/daemon/controllers/externalbrightnesscontrol.h:28`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.ConsoleKit.Seat` — `upstream/powerdevil/daemon/powerdevilpolicyagent.cpp:367`
- `org.freedesktop.ConsoleKit.Session` — `upstream/powerdevil/daemon/powerdevilpolicyagent.cpp:335`
- `org.freedesktop.DBus` — `upstream/powerdevil/daemon/powerdevilpowermanagement.cpp:142`
- `org.freedesktop.DBus.GLib.Async` — `upstream/powerdevil/daemon/dbus/org.freedesktop.UPower.xml:40`
- `org.freedesktop.DBus.Properties` — `upstream/powerdevil/daemon/upowerdevice.cpp:22`
- `org.freedesktop.Notifications` — `upstream/powerdevil/daemon/powerdevilcore.cpp:186`
- `org.freedesktop.Policy.Power` — `upstream/powerdevil/daemon/powerdevilapp.cpp:56`
- `org.freedesktop.PowerManagement` — `upstream/powerdevil/daemon/powerdevilapp.cpp:55`
- `org.freedesktop.PowerManagement.Inhibit` — `upstream/powerdevil/daemon/powerdevilfdoconnector.cpp:35`
- `org.freedesktop.ScreenSaver` — `upstream/powerdevil/daemon/dbus/org.freedesktop.ScreenSaver.xml:3`
- `org.freedesktop.UPower` — `upstream/powerdevil/kcm_mobile/statisticsprovider.cpp:154`
- `org.freedesktop.UPower.Device` — `upstream/powerdevil/daemon/dbus/org.freedesktop.UPower.Device.xml:7`
- `org.freedesktop.UPower.Device.GeneralError` — `upstream/powerdevil/daemon/dbus/org.freedesktop.UPower.Device.xml:4`
- `org.freedesktop.UPower.GeneralError` — `upstream/powerdevil/daemon/dbus/org.freedesktop.UPower.KbdBacklight.xml:4`
- `org.freedesktop.UPower.KbdBacklight` — `upstream/powerdevil/daemon/dbus/org.freedesktop.UPower.KbdBacklight.xml:7`
- `org.freedesktop.UPower.PowerProfiles` — `upstream/powerdevil/daemon/actions/bundled/org.freedesktop.UPower.PowerProfiles.xml:26`
- `org.freedesktop.login1.Manager` — `upstream/powerdevil/daemon/controllers/suspendcontroller.cpp:48`
- `org.freedesktop.systemd1` — `upstream/powerdevil/daemon/powerdevilpowermanagement.cpp:202`
- `org.kde.KWin.NightLight` — `upstream/powerdevil/applets/brightness/plugin/nightlightinhibitor.cpp:21`
- `org.kde.PowerManagement` — `upstream/powerdevil/daemon/dbus/org.kde.PowerManagement.xml:3`
- `org.kde.ScreenBrightness` — `upstream/powerdevil/daemon/powerdevilapp.cpp:90`
- `org.kde.ScreenBrightness.Display` — `upstream/powerdevil/daemon/dbus/org.kde.ScreenBrightness.xml:11`
- `org.kde.Shutdown` — `upstream/powerdevil/daemon/actions/bundled/suspendsession.cpp:73`
- `org.kde.Solid.PowerManagement` — `upstream/powerdevil/kcm/PowerKCM.cpp:183`
- `org.kde.Solid.PowerManagement.Actions.BrightnessControl` — `upstream/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.BrightnessControl.xml:3`
- `org.kde.Solid.PowerManagement.Actions.HandleButtonEvents` — `upstream/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.HandleButtonEvents.xml:3`
- `org.kde.Solid.PowerManagement.Actions.KeyboardBrightnessControl` — `upstream/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.KeyboardBrightnessControl.xml:3`
- `org.kde.Solid.PowerManagement.Actions.PowerProfile` — `upstream/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.PowerProfile.xml:3`
- `org.kde.Solid.PowerManagement.Actions.SuspendSession` — `upstream/powerdevil/daemon/actions/bundled/org.kde.Solid.PowerManagement.Actions.SuspendSession.xml:3`
- `org.kde.Solid.PowerManagement.PolicyAgent` — `upstream/powerdevil/daemon/powerdevilapp.cpp:86`
- `org.kde.plasmashell` — `upstream/powerdevil/daemon/brightnessosdwidget.cpp:30`
- `org.mpris.MediaPlayer2.kdeconnect.mpris_` — `upstream/powerdevil/daemon/powerdevilcore.cpp:893`
- `org.qtproject.QtDBus.QtTypeName` — `upstream/powerdevil/daemon/dbus/org.kde.Solid.PowerManagement.PolicyAgent.xml:5`

## Disposition

`fork-later` — Review adaptation of the proposed system backend (mytop-system) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:74`
