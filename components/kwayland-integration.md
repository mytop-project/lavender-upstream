# kwayland-integration

Pinned source v6.8.4 from annotated tag object `983c8bfdeaf7117df45ca9cfc7b66f953ee54b68`, which resolves to commit `5d84e49c89faa2eddbfd98b6d5bfcc43f69bdccb` in [the upstream repository](https://invent.kde.org/plasma/kwayland-integration/-/tree/5d84e49c89faa2eddbfd98b6d5bfcc43f69bdccb).

Imported by `731e10ae094b85dc66b81682181113dff1296714` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `d478b0bbd124032d88ecbd336378f98b0c70153e`. Manifest entry `MANIFEST.md:38`.

## SPDX evidence

Manifest license inventory: CC0-1.0, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:38`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `LGPL-2.0-or-later` — `upstream/kwayland-integration/src/windowsystem/windowinfo.cpp:7`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kwayland-integration/src/windowsystem/shm.h:5`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:38`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kwayland-integration/CMakeLists.txt:16`
- `find_package(KF5 ${KF_MIN_VERSION} REQUIRED COMPONENTS WindowSystem )` — `upstream/kwayland-integration/CMakeLists.txt:37`
- `find_package(KF5Wayland ${KF_MIN_VERSION} REQUIRED)` — `upstream/kwayland-integration/CMakeLists.txt:43`
- `find_package(PkgConfig REQUIRED)` — `upstream/kwayland-integration/CMakeLists.txt:47`
- `find_package(PlasmaWaylandProtocols REQUIRED)` — `upstream/kwayland-integration/CMakeLists.txt:48`
- `find_package(Qt5 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Widgets WaylandClient )` — `upstream/kwayland-integration/CMakeLists.txt:30`
- `find_package(Qt5XkbCommonSupport REQUIRED)` — `upstream/kwayland-integration/CMakeLists.txt:42`
- `find_package(QtWaylandScanner REQUIRED)` — `upstream/kwayland-integration/CMakeLists.txt:41`
- `find_package(Wayland 1.15 COMPONENTS Client)` — `upstream/kwayland-integration/CMakeLists.txt:46`
- `find_package(WaylandProtocols 1.21 REQUIRED)` — `upstream/kwayland-integration/CMakeLists.txt:45`
- `pkg_check_modules(XKBCommon REQUIRED IMPORTED_TARGET xkbcommon)` — `upstream/kwayland-integration/src/windowsystem/CMakeLists.txt:58`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `org_kde_kwin_blur` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:52`
- `org_kde_kwin_blur_manager` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:43`
- `org_kde_kwin_contrast` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:76`
- `org_kde_kwin_contrast_manager` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:67`
- `org_kde_kwin_shadow` — `upstream/kwayland-integration/src/windowsystem/windowshadow.cpp:53`
- `org_kde_kwin_shadow_manager` — `upstream/kwayland-integration/src/windowsystem/windowshadow.cpp:22`
- `org_kde_kwin_slide` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:100`
- `org_kde_kwin_slide_manager` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:91`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `kde_clang_format` — `upstream/kwayland-integration/CMakeLists.txt:73`
- `kde_configure_git_pre_commit_hook` — `upstream/kwayland-integration/CMakeLists.txt:74`
- `org_kde_kwin_blur` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:52`
- `org_kde_kwin_blur_manager` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:43`
- `org_kde_kwin_contrast` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:76`
- `org_kde_kwin_contrast_manager` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:67`
- `org_kde_kwin_shadow` — `upstream/kwayland-integration/src/windowsystem/windowshadow.cpp:53`
- `org_kde_kwin_shadow_manager` — `upstream/kwayland-integration/src/windowsystem/windowshadow.cpp:22`
- `org_kde_kwin_slide` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:100`
- `org_kde_kwin_slide_manager` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:91`
- `wl_buffer` — `upstream/kwayland-integration/src/windowsystem/shm.h:19`
- `wl_compositor` — `upstream/kwayland-integration/src/windowsystem/windoweffects.cpp:32`
- `wl_seat` — `upstream/kwayland-integration/src/windowsystem/windowsystem.cpp:132`
- `wl_shm` — `upstream/kwayland-integration/src/windowsystem/shm.h:26`
- `wl_surface` — `upstream/kwayland-integration/src/windowsystem/surfacehelper.h:14`
- `xdg_activation_token_v1` — `upstream/kwayland-integration/src/windowsystem/waylandxdgactivationv1_p.h:16`
- `xdg_activation_v1` — `upstream/kwayland-integration/src/windowsystem/waylandxdgactivationv1_p.h:30`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/kwayland-integration/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed compositor role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:38`
