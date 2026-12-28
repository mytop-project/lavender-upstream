# bluedevil

Pinned source v6.8.4 from annotated tag object `352d83ed09edb42118cecec15ab5f01401df2248`, which resolves to commit `6c353c7ddc644993978200954ebee70285189e6e` in [the upstream repository](https://invent.kde.org/plasma/bluedevil/-/tree/6c353c7ddc644993978200954ebee70285189e6e).

Imported by `257ae0125c548f2b36c859048d3809858c5b9fb5` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `345bf79414fc41f69cb63037d0cccc31b11b3f03`. Manifest entry `MANIFEST.md:12`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:12`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/bluedevil/autotests/CMakeLists.txt:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/bluedevil/src/kcm/bluetooth.h:4`
- `GPL-2.0-or-later` — `upstream/bluedevil/src/kded/obexftp.h:5`
- `GPL-3.0-or-later` — `upstream/bluedevil/src/wizard/bluewizard.h:4`
- `LGPL-2.0-or-later` — `upstream/bluedevil/src/sendfile/sendfilesjob.h:7`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/bluedevil/src/applet/utils.h:5`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:12`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/bluedevil/CMakeLists.txt:14`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS BluezQt CoreAddons DBusAddons I18n JobWidgets KCMUtils KIO Notifications Service Svg WidgetsAddons WindowSystem)` — `upstream/bluedevil/CMakeLists.txt:26`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/bluedevil/CMakeLists.txt:45`
- `find_package(KF6Kirigami ${KF6_MIN_VERSION} CONFIG)` — `upstream/bluedevil/CMakeLists.txt:50`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/bluedevil/CMakeLists.txt:41`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Qml Quick Widgets )` — `upstream/bluedevil/CMakeLists.txt:18`
- `find_package(SharedMimeInfo REQUIRED)` — `upstream/bluedevil/CMakeLists.txt:43`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/bluedevil/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/bluedevil/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.bluez.obex` — `upstream/bluedevil/src/kded/obexftp.cpp:88`
- `org.freedesktop.login1` — `upstream/bluedevil/src/kded/devicemonitor.cpp:54`
- `org.kde.BlueDevil` — `upstream/bluedevil/src/interfaces/kded_bluedevil.xml:4`
- `org.kde.BlueDevil.ObexFtp` — `upstream/bluedevil/src/interfaces/kded_obexftp.xml:5`
- `org.kde.kded6` — `upstream/bluedevil/src/kio/obexftp/kioobexftp.cpp:76`
- `org.kde.plasmanetworkmanagement` — `upstream/bluedevil/src/kcm/bluetooth.cpp:107`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:12`
