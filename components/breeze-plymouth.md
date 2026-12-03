# breeze-plymouth

Pinned source v6.8.4 `208d97ddf542` · manifest entry `MANIFEST.md:16`. Evidence refers to this import.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:16`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/breeze-plymouth/cmake/FindPlymouth.cmake:3`
- `GPL-2.0-or-later` — `upstream/breeze-plymouth/breeze-text/plugin.c:6`
- `GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/breeze-plymouth/breeze/breeze.script.cmake:8`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Breeze` — `upstream/breeze-plymouth/breeze/breeze.plymouth.cmake:2`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(MATH_LIBRARY m)` — `upstream/breeze-plymouth/CMakeLists.txt:16`
- `find_package(ECM 6.2.0 REQUIRED NO_MODULE)` — `upstream/breeze-plymouth/CMakeLists.txt:7`
- `find_package(Plymouth REQUIRED)` — `upstream/breeze-plymouth/CMakeLists.txt:14`
- `pkg_check_modules(Plymouth ply-boot-client ply-splash-core)` — `upstream/breeze-plymouth/cmake/FindPlymouth.cmake:7`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/breeze-plymouth/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/breeze-plymouth/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/breeze-plymouth/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is an audit recommendation for the owning lane. `MANIFEST.md:16`
