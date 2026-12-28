# kwrited

Pinned source v6.8.4 from annotated tag object `e97e51abacb5804258e4bc771c633e641cd24f6c`, which resolves to commit `44c513fe55d7f76dbf0b0a3570f2eda9b0888566` in [the upstream repository](https://invent.kde.org/plasma/kwrited/-/tree/44c513fe55d7f76dbf0b0a3570f2eda9b0888566).

Imported by `1989b4586faad99eb1017b322bd40d90a0f5293c` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `0bef79079563fa24b272ed1a3053e87afd82c5b5`. Manifest entry `MANIFEST.md:40`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later. `MANIFEST.md:40`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-or-later` — `upstream/kwrited/kwrited.h:6`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/kwrited/kwrited-autostart.desktop:2`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kwrited/CMakeLists.txt:13`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons I18n Pty Notifications )` — `upstream/kwrited/CMakeLists.txt:29`
- `find_package(KF6DBusAddons ${KF6_MIN_VERSION})` — `upstream/kwrited/CMakeLists.txt:40`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Gui )` — `upstream/kwrited/CMakeLists.txt:25`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kwrited/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kwrited/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/kwrited/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:40`
