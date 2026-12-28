# layer-shell-qt

Pinned source v6.8.4 from annotated tag object `c1b236f5bba22b182402e4bc0d21a0157e4f640e`, which resolves to commit `034a61bc3d1dce51906803eeaa8752abff4c297c` in [the upstream repository](https://invent.kde.org/plasma/layer-shell-qt/-/tree/034a61bc3d1dce51906803eeaa8752abff4c297c).

Imported by `1e2f170884476d82ea7c88979610aa49b8fb9920` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `b94e4c40887afee3e814879ffa801abfa145629a`. Manifest entry `MANIFEST.md:41`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, LGPL-2.1-only, LGPL-3.0-only, LGPL-3.0-or-later, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:41`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/layer-shell-qt/CMakeLists.txt:2`
- `CC0-1.0` — `upstream/layer-shell-qt/README.md.license:2`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/layer-shell-qt/src/qwaylandlayersurface.cpp:5`
- `LGPL-3.0-or-later` — `upstream/layer-shell-qt/tests/main.cpp:4`
- `MIT` — `upstream/layer-shell-qt/src/wlr-layer-shell-unstable-v1.xml.license:2`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:41`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/layer-shell-qt/CMakeLists.txt:19`
- `find_package(PkgConfig REQUIRED)` — `upstream/layer-shell-qt/CMakeLists.txt:44`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS WaylandClient Qml)` — `upstream/layer-shell-qt/CMakeLists.txt:37`
- `find_package(Qt6WaylandClientPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/layer-shell-qt/CMakeLists.txt:39`
- `find_package(Wayland 1.3 COMPONENTS Client Server)` — `upstream/layer-shell-qt/CMakeLists.txt:42`
- `find_package(WaylandProtocols REQUIRED)` — `upstream/layer-shell-qt/CMakeLists.txt:43`
- `find_package(WaylandScanner REQUIRED)` — `upstream/layer-shell-qt/CMakeLists.txt:41`
- `pkg_check_modules(XKBCOMMON xkbcommon REQUIRED IMPORTED_TARGET)` — `upstream/layer-shell-qt/CMakeLists.txt:46`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/layer-shell-qt/CMakeLists.txt:1`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `wl_output` — `upstream/layer-shell-qt/src/qwaylandlayersurface.cpp:29`
- `wl_seat` — `upstream/layer-shell-qt/src/qwaylandxdgactivationv1.cpp:38`
- `wl_surface` — `upstream/layer-shell-qt/src/qwaylandxdgactivationv1.cpp:23`
- `xdg_activation_token_v1` — `upstream/layer-shell-qt/src/qwaylandxdgactivationv1_p.h:19`
- `xdg_activation_v1` — `upstream/layer-shell-qt/src/qwaylandxdgactivationv1_p.h:38`
- `zwlr_layer_shell_v1` — `upstream/layer-shell-qt/src/wlr-layer-shell-unstable-v1.xml:28`
- `zwlr_layer_surface_v1` — `upstream/layer-shell-qt/src/qwaylandlayersurface.cpp:24`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/layer-shell-qt/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed compositor role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:41`
