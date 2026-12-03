# plasma-setup

Pinned source v6.8.4 `ffe219247494` · manifest entry `MANIFEST.md:64`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC0-1.0, GPL-2.0-or-later, GPL-3.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:64`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-setup/CMakeLists.txt:4`
- `CC0-1.0` — `upstream/plasma-setup/Messages.sh:3`
- `GPL-2.0-or-later` — `upstream/plasma-setup/src/initialstartutil.h:4`
- `GPL-3.0-or-later` — `upstream/plasma-setup/src/packagestructure/plasmasetuppackage.h:4`
- `LGPL-2.0-or-later` — `upstream/plasma-setup/src/main.cpp:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-setup/src/components/qml/Debouncer.qml:5`
- `LGPL-2.1-or-later` — `upstream/plasma-setup/config-plasma-setup.h.cmake.license:2`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-setup/src/main.cpp:39`
- `Plasma` — `upstream/plasma-setup/src/main.cpp:35`
- `Plasma Desktop` — `upstream/plasma-setup/src/qml/LandingComponent.qml:136`
- `Plasma Mobile` — `upstream/plasma-setup/src/qml/LandingComponent.qml:135`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-setup/CMakeLists.txt:20`
- `find_package(KF6 ${KF6_MIN_VERSION} COMPONENTS Auth CoreAddons I18n Package Config)` — `upstream/plasma-setup/CMakeLists.txt:46`
- `find_package(KF6Screen CONFIG REQUIRED)` — `upstream/plasma-setup/CMakeLists.txt:61`
- `find_package(LibKWorkspace REQUIRED)` — `upstream/plasma-setup/CMakeLists.txt:62`
- `find_package(PkgConfig REQUIRED)` — `upstream/plasma-setup/CMakeLists.txt:63`
- `find_package(Qt6 ${QT_MIN_VERSION} NO_MODULE COMPONENTS Core Gui Qml QuickControls2 Svg Widgets DBus)` — `upstream/plasma-setup/CMakeLists.txt:41`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-setup/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-setup/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Introspectable` — `upstream/plasma-setup/modules/hostnameutil/org.freedesktop.hostname1.xml:13`
- `org.freedesktop.DBus.Peer` — `upstream/plasma-setup/modules/hostnameutil/org.freedesktop.hostname1.xml:7`
- `org.freedesktop.DBus.Properties` — `upstream/plasma-setup/modules/hostnameutil/org.freedesktop.hostname1.xml:18`
- `org.freedesktop.hostname1` — `upstream/plasma-setup/modules/hostnameutil/hostnameutil.cpp:119`
- `org.freedesktop.locale1` — `upstream/plasma-setup/src/keyboardutil.cpp:136`
- `org.freedesktop.systemd1` — `upstream/plasma-setup/src/auth/authhelper.cpp:707`
- `org.freedesktop.timedate1` — `upstream/plasma-setup/modules/timeutil/timeutil.cpp:17`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is an audit recommendation for the owning lane. `MANIFEST.md:64`
