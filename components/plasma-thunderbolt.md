# plasma-thunderbolt

Pinned source v6.8.4 from annotated tag object `ea94d5bd3ab4130957a24d977f469cb77b05fa42`, which resolves to commit `82bd3f5cb9f1b59aa5a392cc92315b7d9a61a6b8` in [the upstream repository](https://invent.kde.org/plasma/plasma-thunderbolt/-/tree/82bd3f5cb9f1b59aa5a392cc92315b7d9a61a6b8).

Imported by `1ced9023d0356ae32a16c9322d24748a2edc7e76` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `eebf3315dccca2666e75fad4e93a1bb5b61a8848`. Manifest entry `MANIFEST.md:66`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:66`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/plasma-thunderbolt/cmake/FindBolt.cmake:5`
- `CC0-1.0` — `upstream/plasma-thunderbolt/src/kcm/Messages.sh:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-thunderbolt/src/lib/enum.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:66`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(Bolt)` — `upstream/plasma-thunderbolt/CMakeLists.txt:47`
- `find_package(ECM ${KF6_VERSION} REQUIRED)` — `upstream/plasma-thunderbolt/CMakeLists.txt:13`
- `find_package(KF6 ${KF6_VERSION} REQUIRED COMPONENTS CoreAddons KCMUtils I18n DBusAddons Notifications )` — `upstream/plasma-thunderbolt/CMakeLists.txt:39`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Qml Quick DBus)` — `upstream/plasma-thunderbolt/CMakeLists.txt:34`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Test)` — `upstream/plasma-thunderbolt/CMakeLists.txt:36`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-thunderbolt/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-thunderbolt/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.bolt` — `upstream/plasma-thunderbolt/src/lib/dbushelper.cpp:36`
- `org.freedesktop.bolt1.Device` — `upstream/plasma-thunderbolt/src/interfaces/org.freedesktop.bolt1.device.xml:4`
- `org.freedesktop.bolt1.Manager` — `upstream/plasma-thunderbolt/src/interfaces/org.freedesktop.bolt1.manager.xml:4`
- `org.kde.fakebolt` — `upstream/plasma-thunderbolt/src/lib/dbushelper.cpp:34`
- `org.qtproject.QtDBus.PropertyGetter` — `upstream/plasma-thunderbolt/src/interfaces/org.freedesktop.bolt1.device.xml:22`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:66`
