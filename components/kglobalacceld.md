# kglobalacceld

Pinned source v6.8.4 `348988b45341` · manifest entry `MANIFEST.md:25`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: CC0-1.0, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:25`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `LGPL-2.0-or-later` — `upstream/kglobalacceld/src/component.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:25`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION}  NO_MODULE)` — `upstream/kglobalacceld/CMakeLists.txt:14`
- `find_package(KF6Config ${KF6_MIN_VERSION} REQUIRED)` — `upstream/kglobalacceld/CMakeLists.txt:42`
- `find_package(KF6CoreAddons ${KF6_MIN_VERSION} REQUIRED)` — `upstream/kglobalacceld/CMakeLists.txt:43`
- `find_package(KF6GlobalAccel ${KF6_MIN_VERSION} REQUIRED)` — `upstream/kglobalacceld/CMakeLists.txt:44`
- `find_package(KF6JobWidgets ${KF6_MIN_VERSION} REQUIRED)` — `upstream/kglobalacceld/CMakeLists.txt:47`
- `find_package(KF6KIO ${KF6_MIN_VERSION} REQUIRED)` — `upstream/kglobalacceld/CMakeLists.txt:46`
- `find_package(KF6Service ${KF6_MIN_VERSION} REQUIRED)` — `upstream/kglobalacceld/CMakeLists.txt:45`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED DBus Gui)` — `upstream/kglobalacceld/CMakeLists.txt:40`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kglobalacceld/CMakeLists.txt:1`

- `&& _uniqueName == QLatin1String("kwin") //` — `upstream/kglobalacceld/src/component.cpp:168`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kglobalacceld/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.kglobalaccel` — `upstream/kglobalacceld/src/kglobalacceld.cpp:188`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed compositor role. A separate fork requires a demonstrated package, UI or compatibility gap. This is an audit recommendation for the owning lane. `MANIFEST.md:25`
