# kscreen

Pinned source v6.8.4 from annotated tag object `deee394984a14414e3743631600d9b64ee04e21d`, which resolves to commit `f8ad887742b8e4b07c48ae5308de405758d7dbad` in [the upstream repository](https://invent.kde.org/plasma/kscreen/-/tree/f8ad887742b8e4b07c48ae5308de405758d7dbad).

Imported by `eb31cbe13920f313c435ce0d892bff24cce97692` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `952b3f5799f1a4fd1f80ea5c90bbec0aec42d379`. Manifest entry `MANIFEST.md:31`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:31`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/kscreen/kscreenctl/CMakeLists.txt:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kscreen/common/utils.h:4`
- `GPL-2.0-or-later` — `upstream/kscreen/kcm/kcm.h:4`
- `LGPL-2.0-or-later` — `upstream/kscreen/plasmoid/InhibitionHint.qml:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Plasma` — `upstream/kscreen/kcm/ui/OutputPanel.qml:531`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kscreen/CMakeLists.txt:17`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config DBusAddons I18n KCMUtils Svg XmlGui Crash )` — `upstream/kscreen/CMakeLists.txt:41`
- `find_package(KF6ImageFormats ${KF6_MIN_VERSION} CONFIG)` — `upstream/kscreen/CMakeLists.txt:50`
- `find_package(KF6Screen ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/kscreen/CMakeLists.txt:57`
- `find_package(LayerShellQt)` — `upstream/kscreen/CMakeLists.txt:61`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/kscreen/CMakeLists.txt:58`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/kscreen/CMakeLists.txt:59`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Gui Test QuickControls2)` — `upstream/kscreen/CMakeLists.txt:38`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kscreen/CMakeLists.txt:39`
- `find_package(Qt6WaylandClient COMPONENTS Private)` — `upstream/kscreen/CMakeLists.txt:69`
- `find_package(WaylandProtocols 1.41)` — `upstream/kscreen/CMakeLists.txt:70`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QDBusMessage message = QDBusMessage::createSignal("/KWin", "org.kde.KWin", "reloadConfig");` — `upstream/kscreen/kcm/kcm.cpp:197`
- `QDBusMessage::createMethodCall(u"org.kde.KWin"_s,` — `upstream/kscreen/kscreenctl/util.cpp:40`
- `const QString interface = QStringLiteral("org.kde.KWin.Effect.OutputLocator1");` — `upstream/kscreen/kcm/kcm.cpp:224`
- `const QString name = QStringLiteral("org.kde.KWin");` — `upstream/kscreen/kcm/kcm.cpp:223`
- `const QString s_interface = QStringLiteral("org.kde.KWin.NightLight");` — `upstream/kscreen/hdrcalibrator/hdrcalibrator.cpp:147`
- `const QString s_serviceName = QStringLiteral("org.kde.KWin.NightLight");` — `upstream/kscreen/hdrcalibrator/hdrcalibrator.cpp:145`
- `std::println(std::cerr, "org.kde.KWin.Effect.OutputLocator1.show failed: {}", reply.error().message().toStdString());` — `upstream/kscreen/kscreenctl/command/identify.cpp:23`
- `u"org.kde.KWin"_s,` — `upstream/kscreen/kscreenctl/util.cpp:42`
- `u"org.kde.KWin.Effect.OutputLocator1"_s,` — `upstream/kscreen/kscreenctl/command/identify.cpp:18`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `wp_color_management_surface_v1` — `upstream/kscreen/hdrcalibrator/hdrhelper.h:65`
- `wp_color_manager_v1` — `upstream/kscreen/hdrcalibrator/hdrhelper.h:58`
- `wp_image_description_v1` — `upstream/kscreen/hdrcalibrator/hdrhelper.h:75`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.KWin` — `upstream/kscreen/kcm/kcm.cpp:197`
- `org.kde.KWin.NightLight` — `upstream/kscreen/hdrcalibrator/hdrcalibrator.cpp:145`
- `org.kde.kscreen.osdService` — `upstream/kscreen/osd/osdmanager.cpp:38`

## Disposition

`fork-later` — Review adaptation of the proposed system backend (mytop-system) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:31`
