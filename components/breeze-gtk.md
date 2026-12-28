# breeze-gtk

Pinned source v6.8.4 from annotated tag object `6054aaa11ede7085b0529b4eefe0548d243f26a4`, which resolves to commit `d70023aecd0a18eda63ca5ecaac608ec5a95fa97` in [the upstream repository](https://invent.kde.org/plasma/breeze-gtk/-/tree/d70023aecd0a18eda63ca5ecaac608ec5a95fa97).

Imported by `d806dacc47ed41bff5c18cb7cc283a361ed2652c` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `b3bafb67619dcde7539fc7cd5814e2d70b5ea188`. Manifest entry `MANIFEST.md:15`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0. `MANIFEST.md:15`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/breeze-gtk/cmake/FindSass.cmake:32`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:15`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(GTKPIXMAP_PLUGIN NAMES pixmap PATHS ${KDE_INSTALL_FULL_LIBDIR}/gtk-2.0/${_ver}.0/engines)` — `upstream/breeze-gtk/cmake/FindGTKEngine.cmake:15`
- `find_package(Breeze 5.27.80 REQUIRED)` — `upstream/breeze-gtk/CMakeLists.txt:14`
- `find_package(ECM 6.2.0 REQUIRED NO_MODULE)` — `upstream/breeze-gtk/CMakeLists.txt:6`
- `find_package(GTKEngine)` — `upstream/breeze-gtk/CMakeLists.txt:10`
- `find_package(Python3 COMPONENTS Interpreter REQUIRED)` — `upstream/breeze-gtk/cmake/FindPythonCairo.cmake:1`
- `find_package(PythonCairo)` — `upstream/breeze-gtk/CMakeLists.txt:12`
- `find_package(Sass REQUIRED)` — `upstream/breeze-gtk/CMakeLists.txt:11`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/breeze-gtk/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/breeze-gtk/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/breeze-gtk/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:15`
