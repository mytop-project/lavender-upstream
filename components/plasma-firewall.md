# plasma-firewall

Pinned source v6.8.4 from annotated tag object `6a067a39f3c9bbb83d4e6bfbe7b3cbe0077c78db`, which resolves to commit `6fb52bb702127752bb86a81c3cbd05aecf12c212` in [the upstream repository](https://invent.kde.org/plasma/plasma-firewall/-/tree/6fb52bb702127752bb86a81c3cbd05aecf12c212).

Imported by `0a51156d53065e8b0c2c855e96e91b49153f1dfc` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `cb43e8f19db10bb70585048b8d3b23d9f1e2c05b`. Manifest entry `MANIFEST.md:55`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, FSFAP, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:55`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/plasma-firewall/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/plasma-firewall/kcm/kcm_firewall.desktop.license:1`
- `FSFAP` — `upstream/plasma-firewall/org.kde.plasma.firewall.metainfo.xml:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-firewall/kcm/kcm.h:1`
- `GPL-2.0-or-later` — `upstream/plasma-firewall/kcm/core/rule.h:1`
- `GPL-3.0-or-later` — `upstream/plasma-firewall/kcm/backends/ufw/helper/kcm_ufw_helper.py.cmake:3`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Plasma` — `upstream/plasma-firewall/org.kde.plasma.firewall.metainfo.xml:11`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-firewall/CMakeLists.txt:38`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons KCMUtils I18n Auth )` — `upstream/plasma-firewall/CMakeLists.txt:58`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n Auth )` — `upstream/plasma-firewall/kcm/backends/ufw/helper/CMakeLists.txt:16`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n Auth Config )` — `upstream/plasma-firewall/kcm/backends/netstat/CMakeLists.txt:9`
- `find_package(Python3 COMPONENTS Interpreter)` — `upstream/plasma-firewall/CMakeLists.txt:36`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Quick )` — `upstream/plasma-firewall/kcm/backends/ufw/helper/CMakeLists.txt:11`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Quick Xml )` — `upstream/plasma-firewall/kcm/backends/netstat/CMakeLists.txt:4`
- `find_package(Qt6 REQUIRED COMPONENTS Core Qml Quick DBus Test )` — `upstream/plasma-firewall/CMakeLists.txt:46`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-firewall/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-firewall/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/plasma-firewall/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:55`
