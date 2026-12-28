# plasma5support

Pinned source v6.8.4 from annotated tag object `a3efa78e2052eb8479cbd3d2d166ad14e3d4b142`, which resolves to commit `7bbdf85fa45ffb23e146f0bed82bb66e86c1639e` in [the upstream repository](https://invent.kde.org/plasma/plasma5support/-/tree/7bbdf85fa45ffb23e146f0bed82bb66e86c1639e).

Imported by `30a26ff8239193bf48613fe902a2eca4498b5155` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `8eb76f470d5d427b59c8a9ce7fbb58fc65fd9191`. Manifest entry `MANIFEST.md:71`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later, LGPL-2.0-or-later. `MANIFEST.md:71`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/plasma5support/src/dataengines/CMakeLists.txt:1`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma5support/src/dataengines/packagekit/packagekitjob.h:4`
- `GPL-2.0-or-later` — `upstream/plasma5support/src/declarativeimports/serviceoperationstatus.h:4`
- `LGPL-2.0-only` — `upstream/plasma5support/src/dataengines/apps/appjob.h:4`
- `LGPL-2.0-or-later` — `upstream/plasma5support/autotests/pluginloadertest.h:4`
- `LGPL-2.1-or-later` — `upstream/plasma5support/src/dataengines/places/jobs.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:71`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma5support/CMakeLists.txt:12`
- `find_package(ECM 5.240.0 CONFIG REQUIRED)` — `upstream/plasma5support/Plasma5SupportMacros.cmake:1`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons GuiAddons I18n Notifications Solid Service IdleTime KIO UnitConversion #Weather dataengine Holidays #Weather dataengine)` — `upstream/plasma5support/CMakeLists.txt:49`
- `find_package(KF6NetworkManagerQt)` — `upstream/plasma5support/CMakeLists.txt:65`
- `find_package(KSysGuard CONFIG)` — `upstream/plasma5support/CMakeLists.txt:64`
- `find_package(PlasmaActivities)` — `upstream/plasma5support/CMakeLists.txt:66`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED NO_MODULE COMPONENTS Core Gui Quick Sql Qml Widgets Gui)` — `upstream/plasma5support/CMakeLists.txt:47`
- `find_package(Qt6Test ${QT_MIN_VERSION} REQUIRED)` — `upstream/plasma5support/CMakeLists.txt:96`
- `pkg_check_modules(LIBGPS libgps IMPORTED_TARGET)` — `upstream/plasma5support/src/dataengines/geolocation/CMakeLists.txt:44`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma5support/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma5support/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `net.hadess.PowerProfiles` — `upstream/plasma5support/src/dataengines/powermanagement/powermanagementengine.cpp:317`
- `org.freedesktop.DBus` — `upstream/plasma5support/src/dataengines/packagekit/packagekitengine.cpp:22`
- `org.freedesktop.PackageKit` — `upstream/plasma5support/src/dataengines/packagekit/packagekitjob.cpp:26`
- `org.freedesktop.PowerManagement` — `upstream/plasma5support/src/dataengines/powermanagement/powermanagementengine.cpp:269`
- `org.freedesktop.PowerManagement.Inhibit` — `upstream/plasma5support/src/dataengines/powermanagement/powermanagementjob.cpp:41`
- `org.freedesktop.ScreenSaver` — `upstream/plasma5support/src/dataengines/powermanagement/powermanagementjob.cpp:81`
- `org.kde.ActivityManager.ActivityRanking` — `upstream/plasma5support/src/dataengines/activities/org.kde.ActivityManager.ActivityRanking.xml:3`
- `org.kde.KTimeZoned` — `upstream/plasma5support/src/dataengines/time/timeengine.cpp:42`
- `org.kde.Solid.PowerManagement` — `upstream/plasma5support/src/dataengines/powermanagement/powermanagementjob.cpp:124`
- `org.kde.plasmashell` — `upstream/plasma5support/src/dataengines/activities/activityjob.cpp:68`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:71`
