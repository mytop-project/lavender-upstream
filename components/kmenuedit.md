# kmenuedit

Pinned source v6.8.4 `a06f0b793c19` · manifest entry `MANIFEST.md:27`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-only, GPL-2.0-or-later. `MANIFEST.md:27`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-only` — `upstream/kmenuedit/menufile.h:4`
- `GPL-2.0-or-later` — `upstream/kmenuedit/main.cpp:6`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/kmenuedit/main.cpp:29`
- `Plasma` — `upstream/kmenuedit/basictab.cpp:113`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kmenuedit/CMakeLists.txt:10`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n XmlGui DBusAddons IconThemes KIO ItemViews Sonnet GlobalAccel WindowSystem Crash )` — `upstream/kmenuedit/CMakeLists.txt:32`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/kmenuedit/CMakeLists.txt:46`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Xml )` — `upstream/kmenuedit/CMakeLists.txt:26`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kmenuedit/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kmenuedit/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.kmenuedit` — `upstream/kmenuedit/org.kde.kmenuedit.xml:4`
- `org.kde.plasma` — `upstream/kmenuedit/treeview.cpp:1959`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is an audit recommendation for the owning lane. `MANIFEST.md:27`
