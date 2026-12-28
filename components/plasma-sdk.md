# plasma-sdk

Pinned source v6.8.4 from annotated tag object `f96fffcb323bcff9c60907dc516093b89abcbdb1`, which resolves to commit `80cc0403b03228fd5f9e5732a7fc18793ce9dc63` in [the upstream repository](https://invent.kde.org/plasma/plasma-sdk/-/tree/80cc0403b03228fd5f9e5732a7fc18793ce9dc63).

Imported by `7ceaa82a5505a259a50aa867d727da950ebf33ce` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `0d9e5b1c9b1be566883d3ec0c18b59bcb1636ef0`. Manifest entry `MANIFEST.md:63`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, LGPL-2.0-only, LGPL-2.0-or-later. `MANIFEST.md:63`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-sdk/plasmoidviewer/main.cpp:5`
- `GPL-2.0-only` — `upstream/plasma-sdk/lookandfeelexplorer/lnflistmodel.h:13`
- `GPL-2.0-or-later` — `upstream/plasma-sdk/kqml/main.cpp:5`
- `LGPL-2.0-only` — `upstream/plasma-sdk/engineexplorer/ktreeviewsearchline.h:7`
- `LGPL-2.0-or-later` — `upstream/plasma-sdk/lookandfeelexplorer/main.cpp:3`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Breeze` — `upstream/plasma-sdk/iconexplorer/src/qml/Actions.qml:39`
- `KDE` — `upstream/plasma-sdk/engineexplorer/main.cpp:60`
- `Plasma` — `upstream/plasma-sdk/engineexplorer/main.cpp:56`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-sdk/CMakeLists.txt:22`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Archive Completion Config CoreAddons Crash DBusAddons I18n IconThemes ItemModels KIO TextEditor WidgetsAddons Svg)` — `upstream/plasma-sdk/CMakeLists.txt:61`
- `find_package(KF6DocTools ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-sdk/CMakeLists.txt:65`
- `find_package(KF6Kirigami ${KF6_MIN_VERSION})` — `upstream/plasma-sdk/CMakeLists.txt:53`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-sdk/CMakeLists.txt:71`
- `find_package(Plasma5Support ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-sdk/CMakeLists.txt:73`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-sdk/CMakeLists.txt:72`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Gui Qml Quick Svg Widgets Xml)` — `upstream/plasma-sdk/CMakeLists.txt:38`
- `find_package(Qt6Core5Compat)` — `upstream/plasma-sdk/CMakeLists.txt:50`
- `find_package(Qt6Test ${QT_MIN_VERSION} CONFIG QUIET)` — `upstream/plasma-sdk/CMakeLists.txt:40`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QDBusInterface interface(QStringLiteral("org.kde.KWin"), QStringLiteral("/Screenshot"), QStringLiteral("org.kde.kwin.Screenshot"));` — `upstream/plasma-sdk/plasmoidviewer/view.cpp:293`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-sdk/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.KWin` — `upstream/plasma-sdk/plasmoidviewer/view.cpp:293`
- `org.kde.PlasmaShell` — `upstream/plasma-sdk/lookandfeelexplorer/lnflogic.cpp:96`
- `org.kde.kwin.Screenshot` — `upstream/plasma-sdk/plasmoidviewer/view.cpp:293`
- `org.kde.plasmashell` — `upstream/plasma-sdk/lookandfeelexplorer/lnflogic.cpp:96`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:63`
