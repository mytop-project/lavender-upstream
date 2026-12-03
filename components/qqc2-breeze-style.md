# qqc2-breeze-style

Pinned source v6.8.4 `352952b9be11` · manifest entry `MANIFEST.md:76`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL, LicenseRef-KFQF-Accepted-GPL. `MANIFEST.md:76`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `LGPL-2.0-or-later` — `upstream/qqc2-breeze-style/kirigami-plasmadesktop-integration/units.h:5`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/qqc2-breeze-style/getqmlobjects.py:3`
- `LGPL-3.0-only OR GPL-2.0-or-later` — `upstream/qqc2-breeze-style/style/impl/qquickicon.cpp:3`
- `LGPL-3.0-only OR GPL-2.0-or-later OR LicenseRef-KDE-Accepted-LGPL OR LicenseRef-KFQF-Accepted-GPL` — `upstream/qqc2-breeze-style/style/impl/SliderGroove.qml:3`
- `LicenseRef-KDE-Accepted-LGPL` — `upstream/qqc2-breeze-style/style/qtquickcontrols/Popup.qml:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:76`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/qqc2-breeze-style/CMakeLists.txt:13`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS GuiAddons Config KirigamiPlatform ColorScheme IconThemes)` — `upstream/qqc2-breeze-style/CMakeLists.txt:54`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED DBus)` — `upstream/qqc2-breeze-style/CMakeLists.txt:50`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED NO_MODULE COMPONENTS Core Gui Qml Quick QuickControls2 QuickTemplates2)` — `upstream/qqc2-breeze-style/CMakeLists.txt:40`
- `find_package(X11)` — `upstream/qqc2-breeze-style/CMakeLists.txt:57`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/qqc2-breeze-style/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/qqc2-breeze-style/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/qqc2-breeze-style/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is an audit recommendation for the owning lane. `MANIFEST.md:76`
