# kmenuedit

Pinned source v6.8.4 from annotated tag object `a06f0b793c19c309ab10b691f9fffb91d1195fd1`, which resolves to commit `b0b7c5c37831d6bf2520fa5bffb2f548da841c0d` in [the upstream repository](https://invent.kde.org/plasma/kmenuedit/-/tree/b0b7c5c37831d6bf2520fa5bffb2f548da841c0d).

Imported by `631aa8d12cb0ae0a6a0ea8b9406d77b7a0f14020` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `8f7888d3468157f2b64e074ab41e20467297efee`. Manifest entry `MANIFEST.md:27`.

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

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:27`
