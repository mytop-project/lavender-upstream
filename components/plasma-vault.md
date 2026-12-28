# plasma-vault

Pinned source v6.8.4 from annotated tag object `cd702dcc71b64648b128c10a43fe41b46577d5ee`, which resolves to commit `e4f01a00fbbceaae4f2b25e24a824c9f1482cdd2` in [the upstream repository](https://invent.kde.org/plasma/plasma-vault/-/tree/e4f01a00fbbceaae4f2b25e24a824c9f1482cdd2).

Imported by `e0172a3a16ea9ddf9717cb1b5d300b488bcca90f` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `676fafb9e33006c9909b5f994be1e6f74d67bc30`. Manifest entry `MANIFEST.md:67`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-only, GPL-3.0-only, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:67`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/plasma-vault/cmake/FindGocryptfs.cmake:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-vault/kded/service.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-vault/asynqt/basic/all.h:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Plasma` — `upstream/plasma-vault/fileitemplugin/plasmavaultfileitemaction.cpp:78`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION}  NO_MODULE)` — `upstream/plasma-vault/CMakeLists.txt:30`
- `find_package(Gocryptfs)` — `upstream/plasma-vault/CMakeLists.txt:76`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons DBusAddons I18n ItemModels KIO Service )` — `upstream/plasma-vault/CMakeLists.txt:57`
- `find_package(KF6NetworkManagerQt ${KF6_MIN_VERSION})` — `upstream/plasma-vault/CMakeLists.txt:70`
- `find_package(KSysGuard REQUIRED)` — `upstream/plasma-vault/CMakeLists.txt:74`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-vault/CMakeLists.txt:67`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-vault/CMakeLists.txt:68`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Quick Widgets )` — `upstream/plasma-vault/CMakeLists.txt:50`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-vault/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-vault/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.kded6` — `upstream/plasma-vault/plasma/vaultsmodel.cpp:14`
- `org.kde.plasmavault` — `upstream/plasma-vault/common/org.kde.plasmavault.xml:3`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:67`
