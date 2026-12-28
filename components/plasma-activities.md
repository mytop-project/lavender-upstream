# plasma-activities

Pinned source v6.8.4 from annotated tag object `a4519578cf3edc339cf300a655ed720a7e8b1571`, which resolves to commit `b26e1b5008724fcccb8677260253bfaf404a2c9c` in [the upstream repository](https://invent.kde.org/plasma/plasma-activities/-/tree/b26e1b5008724fcccb8677260253bfaf404a2c9c).

Imported by `cfdf2c63c749e1dfcaad2188a612dcce20a2a9f6` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `814b81e41d7f1438acb12bdb967415420c3e3a42`. Manifest entry `MANIFEST.md:49`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:49`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-or-later` — `upstream/plasma-activities/src/cli/main.cpp:4`
- `LGPL-2.0-or-later` — `upstream/plasma-activities/src/lib/version.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-activities/src/lib/info.h:4`
- `MIT` — `upstream/plasma-activities/contrib/bash/next-activity.sh:6`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:49`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package (KF6Config     ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-activities/src/imports/CMakeLists.txt:6`
- `find_package (KF6CoreAddons ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-activities/src/imports/CMakeLists.txt:7`
- `find_package (Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus)` — `upstream/plasma-activities/CMakeLists.txt:36`
- `find_package (Qt6 REQUIRED NO_MODULE COMPONENTS Core Gui Widgets)` — `upstream/plasma-activities/src/cli/CMakeLists.txt:4`
- `find_package (Qt6 REQUIRED NO_MODULE COMPONENTS Gui Qml Quick Sql)` — `upstream/plasma-activities/src/imports/CMakeLists.txt:5`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-activities/CMakeLists.txt:14`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-activities/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-activities/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.ActivityManager` — `upstream/plasma-activities/src/common/dbus/common.h:16`
- `org.kde.ActivityManager.Activities` — `upstream/plasma-activities/src/common/dbus/org.kde.ActivityManager.Activities.xml:3`
- `org.kde.ActivityManager.Activities.h` — `upstream/plasma-activities/src/common/dbus/org.kde.ActivityManager.Activities.cpp:7`
- `org.kde.ActivityManager.Application` — `upstream/plasma-activities/src/common/dbus/org.kde.ActivityManager.Application.xml:3`
- `org.kde.ActivityManager.Features` — `upstream/plasma-activities/src/common/dbus/org.kde.ActivityManager.Features.xml:3`
- `org.kde.ActivityManager.Resources` — `upstream/plasma-activities/src/common/dbus/org.kde.ActivityManager.Resources.xml:3`
- `org.kde.ActivityManager.ResourcesLinking` — `upstream/plasma-activities/src/common/dbus/org.kde.ActivityManager.ResourcesLinking.xml:3`
- `org.kde.ActivityManager.ResourcesScoring` — `upstream/plasma-activities/src/common/dbus/org.kde.ActivityManager.ResourcesScoring.xml:3`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:49`
