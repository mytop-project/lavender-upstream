# plasma-disks

Pinned source v6.8.4 from annotated tag object `c71caa21215d426abd20c2d9f708c01bfda035dc`, which resolves to commit `fdf30a1fd9b0a5020a92cd05606a897d1e5ffacf` in [the upstream repository](https://invent.kde.org/plasma/plasma-disks/-/tree/fdf30a1fd9b0a5020a92cd05606a897d1e5ffacf).

Imported by `e50c2b7b4e4b5eb5d82afbe1be594729a2f9fa66` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `d3dab669b794539b2d7738c9d8f34d6b195fd213`. Manifest entry `MANIFEST.md:54`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, FSFAP, GPL-2.0-only, GPL-3.0-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:54`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/plasma-disks/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/plasma-disks/src/smart.json.license:1`
- `FSFAP` — `upstream/plasma-disks/org.kde.plasma.disks.metainfo.xml:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-disks/src/device.h:1`
- `LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-disks/logo.png.license:1`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE Plasma` — `upstream/plasma-disks/org.kde.plasma.disks.metainfo.xml:62`
- `Plasma` — `upstream/plasma-disks/org.kde.plasma.disks.metainfo.xml:11`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-disks/CMakeLists.txt:12`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons DBusAddons Notifications I18n Solid Service KIO Auth KCMUtils )` — `upstream/plasma-disks/CMakeLists.txt:29`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Gui Qml)` — `upstream/plasma-disks/CMakeLists.txt:28`
- `find_package(smartctl)` — `upstream/plasma-disks/CMakeLists.txt:41`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-disks/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-disks/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.ObjectManager` — `upstream/plasma-disks/src/dbusobjectmanagerserver.h:26`
- `org.freedesktop.DBus.ObjectManager.h` — `upstream/plasma-disks/src/kcm/devicemodel.h:15`
- `org.freedesktop.DBus.Properties` — `upstream/plasma-disks/src/dbusobjectmanagerserver.cpp:55`
- `org.freedesktop.DBus.Properties.h` — `upstream/plasma-disks/src/kcm/devicemodel.cpp:6`
- `org.kde.kded.smart.Device` — `upstream/plasma-disks/src/kcm/devicemodel.cpp:111`
- `org.kde.kded6` — `upstream/plasma-disks/src/kcm/devicemodel.cpp:17`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:54`
