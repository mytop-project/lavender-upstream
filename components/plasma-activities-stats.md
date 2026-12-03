# plasma-activities-stats

Pinned source v6.8.4 `835bf350465c` · manifest entry `MANIFEST.md:50`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:50`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-activities-stats/src/common/database/Database.h:4`
- `GPL-2.0-or-later` — `upstream/plasma-activities-stats/autotests/main.cpp:4`
- `LGPL-2.0-or-later` — `upstream/plasma-activities-stats/src/common/dbus/common.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-activities-stats/src/query.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:50`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(Boost 1.49)` — `upstream/plasma-activities-stats/CMakeLists.txt:61`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-activities-stats/CMakeLists.txt:15`
- `find_package(KF6Config ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-activities-stats/CMakeLists.txt:38`
- `find_package(KF6CoreAddons ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-activities-stats/CMakeLists.txt:63`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-activities-stats/CMakeLists.txt:39`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Sql)` — `upstream/plasma-activities-stats/CMakeLists.txt:36`
- `find_package(Threads REQUIRED)` — `upstream/plasma-activities-stats/CMakeLists.txt:40`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-activities-stats/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-activities-stats/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.ActivityManager` — `upstream/plasma-activities-stats/src/common/dbus/common.h:13`
- `org.kde.ActivityManager.ResourcesLinking` — `upstream/plasma-activities-stats/src/common/dbus/org.kde.ActivityManager.ResourcesLinking.xml:3`
- `org.kde.ActivityManager.ResourcesScoring` — `upstream/plasma-activities-stats/src/common/dbus/org.kde.ActivityManager.ResourcesScoring.xml:3`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is an audit recommendation for the owning lane. `MANIFEST.md:50`
