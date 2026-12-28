# print-manager

Pinned source v6.8.4 from annotated tag object `574f55168fe6b2c6ec7f7d3bfe2759a69b7710f4`, which resolves to commit `2dc538200f4c3fcc59cf61c079896889dbd9be5c` in [the upstream repository](https://invent.kde.org/plasma/print-manager/-/tree/2dc538200f4c3fcc59cf61c079896889dbd9be5c).

Imported by `b192ce3aaf2f95fd76881c35c9dbc5663c187640` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `eb0754aef0884c06e228f1b2b85c246a5fe78605`. Manifest entry `MANIFEST.md:75`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, GPL-2.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:75`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/print-manager/src/print-queue/CMakeLists.txt:2`
- `BSD-3-Clause` — `upstream/print-manager/tests/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/print-manager/tests/scripts/add-printers.sh:4`
- `GPL-2.0-or-later` — `upstream/print-manager/tests/TestHelpers.h:3`
- `GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/print-manager/src/plasmoid/CMakeLists.txt:2`
- `LGPL-2.0-or-later` — `upstream/print-manager/src/plasmoid/main.qml:7`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/print-manager/src/configure-printer/Debug.h:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/print-manager/src/print-queue/main.cpp:43`
- `Plasma` — `upstream/print-manager/src/print-queue/main.cpp:39`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(CUPS_LIBRARIES NAMES cups3 )` — `upstream/print-manager/cmake/modules/FindCups3.cmake:64`
- `find_package(Cups "2.4" REQUIRED)` — `upstream/print-manager/CMakeLists.txt:90`
- `find_package(Cups3 "3.0" REQUIRED)` — `upstream/print-manager/CMakeLists.txt:86`
- `find_package(CupsSmb)` — `upstream/print-manager/CMakeLists.txt:95`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/print-manager/CMakeLists.txt:13`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED Config ConfigWidgets CoreAddons DBusAddons I18n KCMUtils Kirigami KIO Notifications WidgetsAddons WindowSystem )` — `upstream/print-manager/CMakeLists.txt:39`
- `find_package(KF6KirigamiAddons 1.10.0 REQUIRED)` — `upstream/print-manager/CMakeLists.txt:71`
- `find_package(PackageKitQt6)` — `upstream/print-manager/CMakeLists.txt:77`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/print-manager/CMakeLists.txt:53`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Network Widgets Qml Quick )` — `upstream/print-manager/CMakeLists.txt:30`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Test)` — `upstream/print-manager/CMakeLists.txt:115`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/print-manager/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/print-manager/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `com.redhat.NewPrinterNotification` — `upstream/print-manager/src/kded/com.redhat.NewPrinterNotification.xml:3`
- `org.fedoraproject.Config.Printing` — `upstream/print-manager/src/kcm/printermanager.cpp:331`
- `org.kde.ConfigurePrinter` — `upstream/print-manager/src/configure-printer/org.kde.ConfigurePrinter.xml:3`
- `org.kde.kded6` — `upstream/print-manager/src/kded/NewPrinterNotification.cpp:78`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:75`
