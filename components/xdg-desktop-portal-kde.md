# xdg-desktop-portal-kde

Pinned source v6.8.4 from annotated tag object `a2e00a24e6ae2327ca42db10be0ce59087289857`, which resolves to commit `7a608981344d1725d554f8351fb9d53feb6fa365` in [the upstream repository](https://invent.kde.org/plasma/xdg-desktop-portal-kde/-/tree/7a608981344d1725d554f8351fb9d53feb6fa365).

Imported by `53e1fcbddf277ace5c3d8451a5e0a2d5e2a708eb` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `749adcd17ee2040f1af6b3a9c9663e1e37ec7d78`. Manifest entry `MANIFEST.md:81`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC0-1.0, GPL-2.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:81`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/xdg-desktop-portal-kde/cmake/FindKIOFuse.cmake:1`
- `CC0-1.0` — `upstream/xdg-desktop-portal-kde/cppcheck-suppressions.xml.license:1`
- `GPL-2.0-or-later` — `upstream/xdg-desktop-portal-kde/src/kirigami-filepicker/declarative/FilePicker.qml:3`
- `LGPL-2.0-or-later` — `upstream/xdg-desktop-portal-kde/src/email.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/xdg-desktop-portal-kde/src/usb.h:2`
- `LGPL-2.1-or-later` — `upstream/xdg-desktop-portal-kde/src/org.freedesktop.impl.portal.Session.xml:5`
- `MIT` — `upstream/xdg-desktop-portal-kde/autotests/colorschemetest.py:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:81`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:18`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED CoreAddons Config I18n GlobalAccel KIO Kirigami Notifications Service WidgetsAddons WindowSystem IconThemes StatusNotifierItem)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:53`
- `find_package(KIOFuse)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:82`
- `find_package(KPipeWire)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:92`
- `find_package(KWayland ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:69`
- `find_package(PlasmaWaylandProtocols 1.7.0 REQUIRED)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:73`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Concurrent DBus PrintSupport QuickWidgets Widgets WaylandClient Quick QuickControls2 Qml Test )` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:35`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS WaylandClient)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:48`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:50`
- `find_package(Qt6PrintSupportPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:51`
- `find_package(Wayland 1.15 REQUIRED COMPONENTS Client)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:72`
- `find_package(WaylandProtocols 1.25)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:75`
- `pkg_check_modules(PipeWire REQUIRED IMPORTED_TARGET libpipewire-0.3>=1.0.9)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:97`
- `pkg_check_modules(XKB IMPORTED_TARGET xkbcommon REQUIRED)` — `upstream/xdg-desktop-portal-kde/CMakeLists.txt:88`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `, m_interface(u"org.kde.KWin"_s, u"/VirtualKeyboard"_s, QDBusConnection::sessionBus())` — `upstream/xdg-desktop-portal-kde/src/settings.cpp:66`
- `, m_interface(u"org.kde.KWin"_s, u"/org/kde/KWin"_s, QDBusConnection::sessionBus(), this)` — `upstream/xdg-desktop-portal-kde/src/settings.cpp:137`
- `QDBusMessage message = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin.ScreenShot2"),` — `upstream/xdg-desktop-portal-kde/src/screenshotdialog.cpp:213`
- `QDBusMessage msg = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/xdg-desktop-portal-kde/src/screenshot.cpp:142`
- `QStringLiteral("org.kde.KWin.ScreenShot2"),` — `upstream/xdg-desktop-portal-kde/src/screenshotdialog.cpp:215`
- `QStringLiteral("org.kde.kwin.ColorPicker"),` — `upstream/xdg-desktop-portal-kde/src/screenshot.cpp:144`
- `kde_output_order_v1` — `upstream/xdg-desktop-portal-kde/src/outputsmodel.cpp:44`
- `org_kde_kwin_fake_input` — `upstream/xdg-desktop-portal-kde/src/waylandintegration.cpp:189`
- `return QStringLiteral("org.kde.KWin");` — `upstream/xdg-desktop-portal-kde/src/remotedesktop.cpp:79`
- `return QStringLiteral("org.kde.KWin.EIS.RemoteDesktop");` — `upstream/xdg-desktop-portal-kde/src/remotedesktop.cpp:89`
- `return u"org.kde.KWin"_s;` — `upstream/xdg-desktop-portal-kde/src/inputcapture.cpp:38`
- `return u"org.kde.KWin.EIS.InputCapture"_s;` — `upstream/xdg-desktop-portal-kde/src/inputcapture.cpp:550`
- `return u"org.kde.KWin.EIS.InputCaptureManager"_s;` — `upstream/xdg-desktop-portal-kde/src/inputcapture.cpp:50`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `ext_data_control_device_v1` — `upstream/xdg-desktop-portal-kde/src/clipboard.cpp:114`
- `ext_data_control_manager_v1` — `upstream/xdg-desktop-portal-kde/src/clipboard.cpp:26`
- `ext_data_control_offer_v1` — `upstream/xdg-desktop-portal-kde/src/clipboard.cpp:44`
- `ext_data_control_source_v1` — `upstream/xdg-desktop-portal-kde/src/clipboard.cpp:80`
- `kde_output_order_v1` — `upstream/xdg-desktop-portal-kde/src/outputsmodel.cpp:44`
- `org_kde_kwin_fake_input` — `upstream/xdg-desktop-portal-kde/src/waylandintegration.cpp:189`

- `zkde_screencast_unstable_v1` — `upstream/xdg-desktop-portal-kde/data/org.freedesktop.impl.portal.desktop.kde.desktop.in:55`

- `zkde_screencast_stream_unstable_v1` — `upstream/xdg-desktop-portal-kde/src/screencasting.cpp:40`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.Accounts.User` — `upstream/xdg-desktop-portal-kde/data/org.freedesktop.Accounts.User.xml:5`
- `org.freedesktop.Application` — `upstream/xdg-desktop-portal-kde/data/org.freedesktop.Application.xml:1`
- `org.freedesktop.ScreenSaver` — `upstream/xdg-desktop-portal-kde/src/inhibit.cpp:139`
- `org.freedesktop.impl.portal.PermissionStore` — `upstream/xdg-desktop-portal-kde/data/org.freedesktop.impl.portal.PermissionStore.xml:48`
- `org.freedesktop.impl.portal.Session` — `upstream/xdg-desktop-portal-kde/src/session.cpp:58`
- `org.freedesktop.impl.portal.desktop.kde` — `upstream/xdg-desktop-portal-kde/src/xdg-desktop-portal-kde.cpp:56`
- `org.freedesktop.portal.Desktop` — `upstream/xdg-desktop-portal-kde/src/desktopportal.cpp:50`
- `org.freedesktop.portal.Documents` — `upstream/xdg-desktop-portal-kde/data/org.freedesktop.portal.Documents.xml:9`
- `org.kde.KIOFuse` — `upstream/xdg-desktop-portal-kde/src/filechooser.cpp:93`
- `org.kde.KIOFuse.VFS` — `upstream/xdg-desktop-portal-kde/data/org.kde.KIOFuse.VFS.xml:7`
- `org.kde.KWin` — `upstream/xdg-desktop-portal-kde/src/settings.cpp:66`
- `org.kde.KWin.ScreenShot2` — `upstream/xdg-desktop-portal-kde/src/screenshotdialog.cpp:213`
- `org.kde.KWin.TabletModeManager` — `upstream/xdg-desktop-portal-kde/src/org.kde.KWin.TabletModeManager.xml:8`
- `org.kde.PlasmaShell` — `upstream/xdg-desktop-portal-kde/src/wallpaper.cpp:23`
- `org.kde.Solid.PowerManagement` — `upstream/xdg-desktop-portal-kde/src/inhibit.cpp:78`
- `org.kde.kglobalaccel` — `upstream/xdg-desktop-portal-kde/src/globalshortcuts.cpp:357`
- `org.kde.kwin.VirtualKeyboard` — `upstream/xdg-desktop-portal-kde/src/org.kde.KWin.VirtualKeyboard.xml:8`
- `org.kde.plasmashell` — `upstream/xdg-desktop-portal-kde/src/wallpaper.cpp:23`

## Disposition

`fork-later` — Review adaptation of the proposed streaming (windowcast; UI source only) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:81`
