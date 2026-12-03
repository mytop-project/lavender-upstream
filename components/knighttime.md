# knighttime

Pinned source v6.8.4 `a9217aa12567` · manifest entry `MANIFEST.md:28`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-3.0-only, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:28`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/knighttime/CMakeLists.txt:3`
- `CC0-1.0` — `upstream/knighttime/src/Messages.sh:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/knighttime/autotests/cycle_test.cpp:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/knighttime/src/kdarklightschedule.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:28`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/knighttime/CMakeLists.txt:18`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons DBusAddons Holidays I18n )` — `upstream/knighttime/CMakeLists.txt:46`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Gui DBus Positioning )` — `upstream/knighttime/CMakeLists.txt:39`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/knighttime/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/knighttime/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.NightTime` — `upstream/knighttime/src/kdarklightschedulesubscription.cpp:37`
- `org.kde.NightTime.Manager` — `upstream/knighttime/src/kdarklightschedulesubscription.cpp:49`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is an audit recommendation for the owning lane. `MANIFEST.md:28`
