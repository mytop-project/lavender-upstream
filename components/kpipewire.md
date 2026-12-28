# kpipewire

Pinned source v6.8.4 from annotated tag object `0a64a67f5e399ddffe988b51438b25d1f4c7d796`, which resolves to commit `fc3434f7e02db388d30b6df24880c621fc1d7082` in [the upstream repository](https://invent.kde.org/plasma/kpipewire/-/tree/fc3434f7e02db388d30b6df24880c621fc1d7082).

Imported by `575c95407feb414cd6c87895d8df80b3ca027e87` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `147997b460e4c159f9f4898d3052146a41a0ea47`. Manifest entry `MANIFEST.md:29`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:29`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `Apache-2.0` — `upstream/kpipewire/src/dmabufhandler.cpp:2`
- `BSD-3-Clause` — `upstream/kpipewire/cmake/FindLibdrm.cmake:36`
- `GPL-2.0-or-later` — `upstream/kpipewire/src/monitors/mediamonitor.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kpipewire/tests/main.cpp:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:29`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(Libdrm_LIBRARY NAMES drm HINTS ${PKG_Libdrm_LIBRARY_DIRS} )` — `upstream/kpipewire/cmake/FindLibdrm.cmake:61`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kpipewire/CMakeLists.txt:10`
- `find_package(EGL REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:26`
- `find_package(KF6 REQUIRED COMPONENTS I18n CoreAddons)` — `upstream/kpipewire/CMakeLists.txt:24`
- `find_package(Libdrm 2.4.62 REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:38`
- `find_package(PkgConfig)` — `upstream/kpipewire/cmake/FindLibdrm.cmake:49`
- `find_package(PlasmaWaylandProtocols REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:60`
- `find_package(Qt6 REQUIRED COMPONENTS DBus OpenGL Quick)` — `upstream/kpipewire/CMakeLists.txt:20`
- `find_package(Qt6 REQUIRED COMPONENTS Test QuickTest)` — `upstream/kpipewire/CMakeLists.txt:62`
- `find_package(Qt6GuiPrivate REQUIRED NO_MODULE)` — `upstream/kpipewire/CMakeLists.txt:22`
- `find_package(epoxy 1.3 REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:37`
- `pkg_check_modules(AVCodec IMPORTED_TARGET libavcodec REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:31`
- `pkg_check_modules(AVFilter IMPORTED_TARGET libavfilter REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:34`
- `pkg_check_modules(AVFormat IMPORTED_TARGET libavformat REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:33`
- `pkg_check_modules(AVUtil IMPORTED_TARGET libavutil REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:32`
- `pkg_check_modules(GBM IMPORTED_TARGET gbm REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:35`
- `pkg_check_modules(LIBVA IMPORTED_TARGET libva REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:39`
- `pkg_check_modules(LIBVA-drm IMPORTED_TARGET libva-drm REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:40`
- `pkg_check_modules(PKG_Libdrm QUIET libdrm)` — `upstream/kpipewire/cmake/FindLibdrm.cmake:50`
- `pkg_check_modules(PipeWire IMPORTED_TARGET libpipewire-0.3>=0.3.33 REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:28`
- `pkg_check_modules(SWScale IMPORTED_TARGET libswscale REQUIRED)` — `upstream/kpipewire/CMakeLists.txt:36`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kpipewire/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kpipewire/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/kpipewire/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed streaming (windowcast; UI source only) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:29`
