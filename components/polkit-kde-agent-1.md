# polkit-kde-agent-1

Pinned source v6.8.4 `281885e31d5b` · manifest entry `MANIFEST.md:73`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later. `MANIFEST.md:73`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `CC0-1.0` — `upstream/polkit-kde-agent-1/Messages.sh:3`
- `GPL-2.0-or-later` — `upstream/polkit-kde-agent-1/main.cpp:4`
- `LGPL-2.0-or-later` — `upstream/polkit-kde-agent-1/qml/RejectPasswordAnimation.qml:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:73`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/polkit-kde-agent-1/CMakeLists.txt:14`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n WindowSystem Notifications DBusAddons CoreAddons Crash )` — `upstream/polkit-kde-agent-1/CMakeLists.txt:30`
- `find_package(KF6Kirigami ${KF6_MIN_VERSION} CONFIG)` — `upstream/polkit-kde-agent-1/CMakeLists.txt:39`
- `find_package(PolkitQt6-1 REQUIRED 0.103.0)` — `upstream/polkit-kde-agent-1/CMakeLists.txt:62`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core DBus Widgets Quick Qml)` — `upstream/polkit-kde-agent-1/CMakeLists.txt:27`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/polkit-kde-agent-1/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/polkit-kde-agent-1/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.Polkit1AuthAgent` — `upstream/polkit-kde-agent-1/org.kde.Polkit1AuthAgent.xml:4`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed secrets (mytop-secrets) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is an audit recommendation for the owning lane. `MANIFEST.md:73`
