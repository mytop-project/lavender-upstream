# krdp

Pinned source v6.8.4 from annotated tag object `1b863f66ea4ec2a3d1d340bfbd95954708e3eaa9`, which resolves to commit `19ca5f2ee1f400c28de630dc82a94b58dd4687e6` in [the upstream repository](https://invent.kde.org/plasma/krdp/-/tree/19ca5f2ee1f400c28de630dc82a94b58dd4687e6).

Imported by `5015559396a98ed9a9abd9b6e5bec5d43de8e98d` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `e5c56f70269247f68b74e5bdd44ecd569ef4f98d`. Manifest entry `MANIFEST.md:30`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:30`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/krdp/CMakeLists.txt:2`
- `BSD-3-Clause` — `upstream/krdp/cmake/FindPAM.cmake:11`
- `CC0-1.0` — `upstream/krdp/server/Messages.sh:3`
- `GPL-2.0-or-later` — `upstream/krdp/src/Clipboard.cpp:3`
- `LGPL-2.0-or-later` — `upstream/krdp/src/xdp_dbus_screencast_interface.xml:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/krdp/src/Cursor.h:3`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:30`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(DL_LIBRARY dl)` — `upstream/krdp/cmake/FindPAM.cmake:21`
- `find_library(PAM_LIBRARY pam)` — `upstream/krdp/cmake/FindPAM.cmake:20`
- `find_package(ECM ${KF6_MIN_VERSION} NO_MODULE)` — `upstream/krdp/CMakeLists.txt:15`
- `find_package(FreeRDP 3.1 REQUIRED)` — `upstream/krdp/CMakeLists.txt:47`
- `find_package(FreeRDP-Server 3.1 REQUIRED)` — `upstream/krdp/CMakeLists.txt:49`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config DBusAddons KCMUtils I18n CoreAddons StatusNotifierItem Crash GuiAddons)` — `upstream/krdp/CMakeLists.txt:45`
- `find_package(KPipeWire 5.27.80 REQUIRED)` — `upstream/krdp/CMakeLists.txt:50`
- `find_package(PAM REQUIRED)` — `upstream/krdp/CMakeLists.txt:66`
- `find_package(PkgConfig QUIET)` — `upstream/krdp/cmake/FindSystemd.cmake:13`
- `find_package(PkgConfig REQUIRED)` — `upstream/krdp/CMakeLists.txt:39`
- `find_package(PlasmaWaylandProtocols REQUIRED)` — `upstream/krdp/CMakeLists.txt:60`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core Concurrent Quick Gui Network DBus WaylandClient Qml)` — `upstream/krdp/CMakeLists.txt:41`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/krdp/CMakeLists.txt:43`
- `find_package(Qt6Keychain CONFIG)` — `upstream/krdp/CMakeLists.txt:53`
- `find_package(Systemd 254 QUIET)` — `upstream/krdp/CMakeLists.txt:63`
- `find_package(WinPR 3.1 REQUIRED)` — `upstream/krdp/CMakeLists.txt:48`
- `find_package(XKB REQUIRED)` — `upstream/krdp/CMakeLists.txt:51`
- `pkg_check_modules(Libei REQUIRED IMPORTED_TARGET libei-1.0>=1.6)` — `upstream/krdp/CMakeLists.txt:73`
- `pkg_check_modules(Systemd QUIET IMPORTED_TARGET GLOBAL libsystemd)` — `upstream/krdp/cmake/FindSystemd.cmake:14`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `constexpr auto kwinRemoteDesktopInterface = "org.kde.KWin.EIS.RemoteDesktop"_L1;` — `upstream/krdp/src/PlasmaScreencastV1Session.cpp:39`
- `constexpr auto kwinService = "org.kde.KWin"_L1;` — `upstream/krdp/src/PlasmaScreencastV1Session.cpp:37`
- `org_kde_kwin_fake_input` — `upstream/krdp/server/org.kde.krdpserver.desktop.cmake:148`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `org_kde_kwin_fake_input` — `upstream/krdp/server/org.kde.krdpserver.desktop.cmake:148`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/krdp/src/kcm/kcmkrdpserver.cpp:41`
- `org.freedesktop.DisplayManager` — `upstream/krdp/server/SessionController.cpp:127`
- `org.freedesktop.impl.portal.PermissionStore` — `upstream/krdp/src/kcm/org.freedesktop.impl.portal.PermissionStore.xml:8`
- `org.freedesktop.portal.Desktop` — `upstream/krdp/src/PortalSession.cpp:24`
- `org.freedesktop.portal.RemoteDesktop` — `upstream/krdp/src/xdp_dbus_remotedesktop_interface.xml:30`
- `org.freedesktop.portal.Request` — `upstream/krdp/src/PortalSession.cpp:26`
- `org.freedesktop.portal.ScreenCast` — `upstream/krdp/src/xdp_dbus_screencast_interface.xml:12`
- `org.freedesktop.portal.Session` — `upstream/krdp/src/PortalSession.cpp:28`
- `org.freedesktop.systemd1` — `upstream/krdp/server/SessionController.cpp:262`
- `org.freedesktop.systemd1.Manager` — `upstream/krdp/src/kcm/kcmkrdpserver.cpp:40`
- `org.freedesktop.systemd1.Unit` — `upstream/krdp/src/kcm/kcmkrdpserver.cpp:39`
- `org.gtk.GDBus.C.Name` — `upstream/krdp/src/xdp_dbus_screencast_interface.xml:154`
- `org.gtk.GDBus.C.UnixFD` — `upstream/krdp/src/xdp_dbus_screencast_interface.xml:155`

## Disposition

`fork-later` — Review adaptation of the proposed streaming (windowcast; UI source only) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:30`
