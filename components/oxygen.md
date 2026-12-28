# oxygen

Pinned source v6.8.4 from annotated tag object `1771447164036ca2b93564ef4cd51127bd367717`, which resolves to commit `953a891ff8b14efcd26d6fe5b30563459134cca9` in [the upstream repository](https://invent.kde.org/plasma/oxygen/-/tree/953a891ff8b14efcd26d6fe5b30563459134cca9).

Imported by `62859f99fcd3f6f77a8323d48d1e331f5d6f1884` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `54e4eed7e664aef65d9fa120a02547513f8d1ee6`. Manifest entry `MANIFEST.md:47`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:47`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/oxygen/kdecoration/oxygen.h:8`
- `GPL-2.0-or-later` — `upstream/oxygen/kstyle/oxygen.h:5`
- `GPL-2.0-or-later AND MIT` — `upstream/oxygen/kstyle/oxygenwindowmanager.cpp:5`
- `LGPL-2.0-only` — `upstream/oxygen/kstyle/oxygenstyle.h:35`
- `LGPL-2.0-or-later` — `upstream/oxygen/kstyle/oxygenpropertynames.h:11`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/oxygen/kstyle/demo/oxygenschemechooser.h:5`
- `MIT` — `upstream/oxygen/kstyle/oxygenblurhelper.h:14`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Oxygen` — `upstream/oxygen/kstyle/demo/main.cpp:37`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(7z)` — `upstream/oxygen/desktoptheme/CMakeLists.txt:6`
- `find_package(ECM ${KF5_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/oxygen/CMakeLists.txt:30`
- `find_package(KDecoration3 REQUIRED)` — `upstream/oxygen/kdecoration/CMakeLists.txt:3`
- `find_package(KF${QT_MAJOR_VERSION}ConfigWidgets CONFIG)` — `upstream/oxygen/kstyle/demo/CMakeLists.txt:31`
- `find_package(KF5 ${KF_MIN_VERSION} REQUIRED COMPONENTS I18n Config CoreAddons GuiAddons WidgetsAddons Service Completion FrameworkIntegration WindowSystem)` — `upstream/oxygen/CMakeLists.txt:74`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n Config CoreAddons GuiAddons KCMUtils WidgetsAddons Service Completion FrameworkIntegration WindowSystem)` — `upstream/oxygen/CMakeLists.txt:106`
- `find_package(KF6 REQUIRED COMPONENTS CoreAddons ConfigWidgets WindowSystem)` — `upstream/oxygen/kdecoration/CMakeLists.txt:4`
- `find_package(KF6KCMUtils CONFIG)` — `upstream/oxygen/kstyle/config/CMakeLists.txt:39`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/oxygen/CMakeLists.txt:117`
- `find_package(Qt${QT_MAJOR_VERSION} CONFIG REQUIRED COMPONENTS DBus)` — `upstream/oxygen/kdecoration/CMakeLists.txt:5`
- `find_package(Qt5 ${QT5_MIN_VERSION} REQUIRED CONFIG COMPONENTS Widgets DBus Quick)` — `upstream/oxygen/CMakeLists.txt:73`
- `find_package(Qt5X11Extras ${QT5_MIN_VERSION} REQUIRED CONFIG)` — `upstream/oxygen/CMakeLists.txt:86`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED CONFIG COMPONENTS Widgets DBus Quick)` — `upstream/oxygen/CMakeLists.txt:102`
- `find_package(Qt6GuiPrivate ${REQUIRED_QT_VERSION} REQUIRED NO_MODULE)` — `upstream/oxygen/CMakeLists.txt:104`
- `find_package(XCB COMPONENTS XCB)` — `upstream/oxygen/CMakeLists.txt:53`
- `find_package(gzip)` — `upstream/oxygen/desktoptheme/CMakeLists.txt:11`

## KWin dependency

Yes for the cited integration path. Its build, plugin or launch declaration names KWin directly.

- `/** this is copied from kwin::geometry */` — `upstream/oxygen/kstyle/oxygenwindowmanager.h:182`
- `QDBusMessage message = QDBusMessage::createSignal(QStringLiteral("/KWin"), QStringLiteral("org.kde.KWin"), QStringLiteral("reloadConfig"));` — `upstream/oxygen/kdecoration/config/oxygenconfigwidget.cpp:122`
- `else if (widget->window() && widget->window()->inherits("KWin::GeometryTip"))` — `upstream/oxygen/kstyle/transitions/oxygentransitions.cpp:66`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/oxygen/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.KWin` — `upstream/oxygen/kdecoration/config/oxygenconfigwidget.cpp:122`
- `org.kde.Oxygen.Style` — `upstream/oxygen/kstyle/config/oxygenstyleconfig.cpp:92`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:47`
