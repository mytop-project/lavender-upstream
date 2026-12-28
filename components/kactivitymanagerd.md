# kactivitymanagerd

Pinned source v6.8.4 from annotated tag object `4f86585626264e54b973b98443aa78ef46db0b84`, which resolves to commit `204d066e6ee6417f6abe5e715d73d5e09c811ce8` in [the upstream repository](https://invent.kde.org/plasma/kactivitymanagerd/-/tree/204d066e6ee6417f6abe5e715d73d5e09c811ce8).

Imported by `19f3cbaa258f7e43de2221a44b3c8e1111b51dbd` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `918be613ed7ffecabd4b7e1a7e535dc934f53bca`. Manifest entry `MANIFEST.md:20`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:20`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kactivitymanagerd/src/utils/d_ptr.h:4`
- `GPL-2.0-or-later` — `upstream/kactivitymanagerd/src/service/plugins/sqlite/Utils.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.Activities.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:20`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package (ECM 0.0.8 REQUIRED NO_MODULE)` — `upstream/kactivitymanagerd/src/service/CMakeLists.txt:6`
- `find_package (KF6Config ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/src/service/CMakeLists.txt:11`
- `find_package (KF6CoreAddons ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/src/service/CMakeLists.txt:12`
- `find_package (KF6Crash ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/CMakeLists.txt:59`
- `find_package (KF6DBusAddons ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/CMakeLists.txt:57`
- `find_package (KF6GlobalAccel ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/src/service/CMakeLists.txt:14`
- `find_package (KF6I18n ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/CMakeLists.txt:58`
- `find_package (KF6KIO ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/CMakeLists.txt:60`
- `find_package (KF6XmlGui ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kactivitymanagerd/src/service/CMakeLists.txt:15`
- `find_package (Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Widgets)` — `upstream/kactivitymanagerd/CMakeLists.txt:54`
- `find_package (Qt6 REQUIRED NO_MODULE COMPONENTS Sql Gui Widgets)` — `upstream/kactivitymanagerd/src/service/CMakeLists.txt:9`
- `find_package(Boost ${Boost_MINIMUM_VERSION} MODULE REQUIRED)` — `upstream/kactivitymanagerd/src/CMakeLists.txt:5`
- `find_package(ECM ${KF6_MIN_VERSION} NO_MODULE)` — `upstream/kactivitymanagerd/CMakeLists.txt:27`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kactivitymanagerd/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kactivitymanagerd/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.ActivityManager` — `upstream/kactivitymanagerd/src/common/dbus/common.h:15`
- `org.kde.ActivityManager.Activities` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.Activities.xml:3`
- `org.kde.ActivityManager.Activities.h` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.Activities.cpp:7`
- `org.kde.ActivityManager.Application` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.Application.xml:3`
- `org.kde.ActivityManager.Features` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.Features.xml:3`
- `org.kde.ActivityManager.Resources` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.Resources.xml:3`
- `org.kde.ActivityManager.ResourcesLinking` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.ResourcesLinking.xml:3`
- `org.kde.ActivityManager.ResourcesScoring` — `upstream/kactivitymanagerd/src/common/dbus/org.kde.ActivityManager.ResourcesScoring.xml:3`
- `org.kde.ActivityManager.Templates` — `upstream/kactivitymanagerd/src/service/plugins/activitytemplates/org.kde.ActivityManager.Templates.xml:3`
- `org.kde.krunner1` — `upstream/kactivitymanagerd/src/service/plugins/krunner/org.kde.krunner1.xml:3`
- `org.kde.krunner1.xml` — `upstream/kactivitymanagerd/src/service/plugins/krunner/CMakeLists.txt:2`
- `org.kde.runners.activities` — `upstream/kactivitymanagerd/src/service/plugins/krunner/ActivityRunner.cpp:29`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:20`
