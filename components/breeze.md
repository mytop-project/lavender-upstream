# breeze

Pinned source v6.8.4 from annotated tag object `29649a80e3768f4b89bd1fd22a0fcc942f9b820d`, which resolves to commit `82a80257d6b756844bcd103827ba253652d172c5` in [the upstream repository](https://invent.kde.org/plasma/breeze/-/tree/82a80257d6b756844bcd103827ba253652d172c5).

Imported by `c350529d20cddaa0869dfff6fb5c55937331724b` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `898321f647d36b92404952cf9d8b441ecf4dbf76`. Manifest entry `MANIFEST.md:13`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL, MIT. `MANIFEST.md:13`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/breeze/cmake/GtkUpdateIconCache.cmake:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/breeze/kdecoration/breeze.h:4`
- `GPL-2.0-or-later` — `upstream/breeze/kstyle/breeze.h:4`
- `GPL-2.0-or-later OR MIT` — `upstream/breeze/kstyle/breezewindowmanager.cpp:9`
- `LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only` — `upstream/breeze/kstyle/breezestyle.cpp:6950`
- `MIT` — `upstream/breeze/kstyle/breezeblurhelper.h:12`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Breeze` — `upstream/breeze/kstyle/config/main.cpp:25`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF5_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/breeze/CMakeLists.txt:15`
- `find_package(KDecoration3 REQUIRED)` — `upstream/breeze/CMakeLists.txt:159`
- `find_package(KF5 ${KF5_MIN_VERSION} REQUIRED COMPONENTS CoreAddons Config ConfigWidgets GuiAddons IconThemes WindowSystem)` — `upstream/breeze/CMakeLists.txt:82`
- `find_package(KF5FrameworkIntegration ${KF5_MIN_VERSION} CONFIG )` — `upstream/breeze/CMakeLists.txt:67`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons ColorScheme Config GuiAddons I18n IconThemes WindowSystem)` — `upstream/breeze/CMakeLists.txt:138`
- `find_package(KF6FrameworkIntegration ${KF6_MIN_VERSION} CONFIG )` — `upstream/breeze/CMakeLists.txt:118`
- `find_package(KF6KCMUtils ${KF6_MIN_VERSION})` — `upstream/breeze/CMakeLists.txt:125`
- `find_package(Qt5 ${QT5_MIN_VERSION} CONFIG REQUIRED DBus)` — `upstream/breeze/CMakeLists.txt:64`
- `find_package(Qt5 ${QT5_MIN_VERSION} OPTIONAL_COMPONENTS X11Extras)` — `upstream/breeze/CMakeLists.txt:74`
- `find_package(Qt5 ${QT5_MIN_VERSION} REQUIRED COMPONENTS Quick)` — `upstream/breeze/CMakeLists.txt:91`
- `find_package(Qt5 ${QT5_MIN_VERSION} REQUIRED CONFIG COMPONENTS Widgets)` — `upstream/breeze/CMakeLists.txt:61`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Quick)` — `upstream/breeze/CMakeLists.txt:148`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED CONFIG COMPONENTS Widgets Core Svg)` — `upstream/breeze/CMakeLists.txt:136`
- `find_package(Qt6 ${REQUIRED_QT_VERSION} CONFIG REQUIRED DBus)` — `upstream/breeze/CMakeLists.txt:112`

## KWin dependency

Yes for the cited integration path. Its build, plugin or launch declaration names KWin directly.

- `/** this is copied from kwin::geometry */` — `upstream/breeze/kstyle/breezewindowmanager.h:178`
- `QDBusMessage message = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/breeze/kdecoration/config/breezedetectwidget.cpp:32`
- `QDBusMessage message = QDBusMessage::createSignal("/KWin", "org.kde.KWin", "reloadConfig");` — `upstream/breeze/kdecoration/config/breezeconfigwidget.cpp:121`
- `QStringLiteral("org.kde.KWin"),` — `upstream/breeze/kdecoration/config/breezedetectwidget.cpp:34`
- `dbus.connect(QString(), QStringLiteral("/KWin"), QStringLiteral("org.kde.KWin"), QStringLiteral("reloadConfig"), this, SLOT(configurationChanged()));` — `upstream/breeze/kstyle/breezestyle.cpp:299`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/breeze/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.Breeze.Style` — `upstream/breeze/kstyle/config/breezestyleconfig.cpp:73`
- `org.kde.KWin` — `upstream/breeze/kstyle/breezestyle.cpp:299`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:13`
