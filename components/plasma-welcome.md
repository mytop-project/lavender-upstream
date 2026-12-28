# plasma-welcome

Pinned source v6.8.4 from annotated tag object `62ef0638e61a5b2a2a75a79b5bed959991a05076`, which resolves to commit `2c838cbca92df94b8103eaf6948a8884a86a061a` in [the upstream repository](https://invent.kde.org/plasma/plasma-welcome/-/tree/2c838cbca92df94b8103eaf6948a8884a86a061a).

Imported by `261781feba36cb84462a26c64f69e079745a78cd` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `5f9d10699e50d5e8da1677a7ab384569a253aeee`. Manifest entry `MANIFEST.md:68`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC-BY-SA-4.0, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:68`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-welcome/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/plasma-welcome/Messages.sh:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-welcome/src/app.h:6`
- `GPL-2.0-or-later` — `upstream/plasma-welcome/src/public/configModule.h:5`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-welcome/src/main.cpp:57`
- `KDE Plasma` — `upstream/plasma-welcome/org.kde.plasma-welcome.desktop:6`
- `KWin` — `upstream/plasma-welcome/src/qml/pages/PowerfulWhenNeeded.qml:50`
- `Konqi` — `upstream/plasma-welcome/src/qml/pages/Welcome.qml:122`
- `Plasma` — `upstream/plasma-welcome/src/main.cpp:44`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-welcome/CMakeLists.txt:18`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Kirigami Config CoreAddons ConfigWidgets Crash DBusAddons I18n KIO NewStuff Service WindowSystem DBusAddons KCMUtils Svg JobWidgets GlobalAccel)` — `upstream/plasma-welcome/CMakeLists.txt:55`
- `find_package(KF6KirigamiAddons 1.12.0 REQUIRED)` — `upstream/plasma-welcome/CMakeLists.txt:57`
- `find_package(KF6UserFeedback)` — `upstream/plasma-welcome/CMakeLists.txt:59`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-welcome/CMakeLists.txt:56`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Core Gui Network Qml QuickControls2 Svg)` — `upstream/plasma-welcome/CMakeLists.txt:54`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-welcome/CMakeLists.txt:1`

- `Welcome.Utils.globalShortcutText("kwin", "Grid View"))` — `upstream/plasma-welcome/src/qml/pages/powerfulwhenneeded/Overview.qml:46`
- `Welcome.Utils.globalShortcutText("kwin", "Overview"),` — `upstream/plasma-welcome/src/qml/pages/powerfulwhenneeded/Overview.qml:45`
- `heading: i18nc("@info:window The name of a KWin effect", "Overview")` — `upstream/plasma-welcome/src/qml/pages/powerfulwhenneeded/Overview.qml:19`
- `leadingIcon: "kwin",` — `upstream/plasma-welcome/src/qml/pages/PowerfulWhenNeeded.qml:49`
- `title: i18nc("@title:row Name of the 'Overview' KWin effect", "Overview"),` — `upstream/plasma-welcome/src/qml/pages/PowerfulWhenNeeded.qml:50`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-welcome/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/plasma-welcome/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:68`
