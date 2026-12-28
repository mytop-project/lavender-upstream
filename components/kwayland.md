# kwayland

Pinned source v6.8.4 from annotated tag object `85f3126eda2e333e95e1cf8891b6c06885c30868`, which resolves to commit `098f730fc9fe5bb70a4a9d0cfc59980678527606` in [the upstream repository](https://invent.kde.org/plasma/kwayland/-/tree/098f730fc9fe5bb70a4a9d0cfc59980678527606).

Imported by `cdffde04f0ebeefe93959e9933edbe3ac1470315` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `58a5953e98cebe480639ec3adea74b37708fe508`. Manifest entry `MANIFEST.md:37`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL, MIT, MIT-CMU. `MANIFEST.md:37`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kwayland/tests/xdgtest.cpp:4`
- `MIT` — `upstream/kwayland/src/compat/wayland-xdg-shell-v5-protocol.c:12`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:37`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kwayland/CMakeLists.txt:12`
- `find_package(EGL)` — `upstream/kwayland/CMakeLists.txt:61`
- `find_package(PlasmaWaylandProtocols 1.22.0 CONFIG)` — `upstream/kwayland/CMakeLists.txt:64`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Concurrent)` — `upstream/kwayland/CMakeLists.txt:45`
- `find_package(Qt6Gui ${QT_MIN_VERSION} REQUIRED NO_MODULE COMPONENTS Private)` — `upstream/kwayland/CMakeLists.txt:44`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kwayland/CMakeLists.txt:48`
- `find_package(Qt6WaylandClient ${QT_MIN_VERSION} CONFIG REQUIRED NO_MODULE COMPONENTS Private)` — `upstream/kwayland/CMakeLists.txt:46`
- `find_package(Qt6WaylandClientPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kwayland/CMakeLists.txt:49`
- `find_package(Wayland 1.26 COMPONENTS Client)` — `upstream/kwayland/CMakeLists.txt:51`
- `find_package(WaylandProtocols 1.15)` — `upstream/kwayland/CMakeLists.txt:58`
- `find_package(WaylandScanner)` — `upstream/kwayland/CMakeLists.txt:56`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `org_kde_kwin_appmenu` — `upstream/kwayland/src/client/appmenu.h:14`
- `org_kde_kwin_appmenu_manager` — `upstream/kwayland/src/client/appmenu.h:13`
- `org_kde_kwin_blur` — `upstream/kwayland/src/client/blur.h:20`
- `org_kde_kwin_blur_commit` — `upstream/kwayland/src/client/blur.cpp:141`
- `org_kde_kwin_blur_manager` — `upstream/kwayland/src/client/blur.h:21`
- `org_kde_kwin_blur_manager_create` — `upstream/kwayland/src/client/blur.cpp:75`
- `org_kde_kwin_blur_manager_destroy` — `upstream/kwayland/src/client/blur.cpp:24`
- `org_kde_kwin_blur_manager_unset` — `upstream/kwayland/src/client/blur.cpp:86`
- `org_kde_kwin_blur_release` — `upstream/kwayland/src/client/blur.cpp:102`
- `org_kde_kwin_blur_set_region` — `upstream/kwayland/src/client/blur.cpp:146`
- `org_kde_kwin_dpms` — `upstream/kwayland/src/client/dpms.h:13`
- `org_kde_kwin_dpms_add_listener` — `upstream/kwayland/src/client/dpms.cpp:182`
- `org_kde_kwin_dpms_listener` — `upstream/kwayland/src/client/dpms.cpp:112`
- `org_kde_kwin_dpms_manager` — `upstream/kwayland/src/client/dpms.h:14`
- `org_kde_kwin_dpms_manager_destroy` — `upstream/kwayland/src/client/dpms.cpp:21`
- `org_kde_kwin_dpms_manager_get` — `upstream/kwayland/src/client/dpms.cpp:73`
- `org_kde_kwin_dpms_release` — `upstream/kwayland/src/client/dpms.cpp:97`
- `org_kde_kwin_dpms_set` — `upstream/kwayland/src/client/dpms.cpp:245`
- `org_kde_kwin_shadow` — `upstream/kwayland/src/client/shadow.h:18`
- `org_kde_kwin_shadow_manager` — `upstream/kwayland/src/client/shadow.h:19`
- `org_kde_kwin_slide` — `upstream/kwayland/src/client/slide.h:14`
- `org_kde_kwin_slide_manager` — `upstream/kwayland/src/client/slide.h:13`
- `org_kde_kwin_slide_manager_create` — `upstream/kwayland/src/client/slide.cpp:83`
- `org_kde_kwin_slide_manager_destroy` — `upstream/kwayland/src/client/slide.cpp:22`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `kde_configure_git_pre_commit_hook` — `upstream/kwayland/CMakeLists.txt:136`
- `org_kde_kwin_appmenu` — `upstream/kwayland/src/client/appmenu.h:14`
- `org_kde_kwin_appmenu_manager` — `upstream/kwayland/src/client/appmenu.h:13`
- `org_kde_kwin_appmenu_manager_create` — `upstream/kwayland/src/client/appmenu.cpp:90`
- `org_kde_kwin_appmenu_manager_destroy` — `upstream/kwayland/src/client/appmenu.cpp:24`
- `org_kde_kwin_appmenu_release` — `upstream/kwayland/src/client/appmenu.cpp:103`
- `org_kde_kwin_appmenu_set_address` — `upstream/kwayland/src/client/appmenu.cpp:157`
- `org_kde_kwin_blur` — `upstream/kwayland/src/client/blur.h:20`
- `org_kde_kwin_blur_commit` — `upstream/kwayland/src/client/blur.cpp:141`
- `org_kde_kwin_blur_manager` — `upstream/kwayland/src/client/blur.h:21`
- `org_kde_kwin_blur_manager_create` — `upstream/kwayland/src/client/blur.cpp:75`
- `org_kde_kwin_blur_manager_destroy` — `upstream/kwayland/src/client/blur.cpp:24`
- `org_kde_kwin_blur_manager_unset` — `upstream/kwayland/src/client/blur.cpp:86`
- `org_kde_kwin_blur_release` — `upstream/kwayland/src/client/blur.cpp:102`
- `org_kde_kwin_blur_set_region` — `upstream/kwayland/src/client/blur.cpp:146`
- `org_kde_kwin_contrast` — `upstream/kwayland/src/client/contrast.h:19`
- `org_kde_kwin_contrast_commit` — `upstream/kwayland/src/client/contrast.cpp:141`
- `org_kde_kwin_contrast_get_version` — `upstream/kwayland/src/client/contrast.cpp:166`
- `org_kde_kwin_contrast_manager` — `upstream/kwayland/src/client/contrast.h:20`
- `org_kde_kwin_contrast_manager_create` — `upstream/kwayland/src/client/contrast.cpp:75`
- `org_kde_kwin_contrast_manager_destroy` — `upstream/kwayland/src/client/contrast.cpp:24`
- `org_kde_kwin_contrast_manager_unset` — `upstream/kwayland/src/client/contrast.cpp:86`
- `org_kde_kwin_contrast_release` — `upstream/kwayland/src/client/contrast.cpp:102`
- `org_kde_kwin_contrast_set_contrast` — `upstream/kwayland/src/client/contrast.cpp:151`
- `org_kde_kwin_contrast_set_frost` — `upstream/kwayland/src/client/contrast.cpp:171`
- `org_kde_kwin_contrast_set_intensity` — `upstream/kwayland/src/client/contrast.cpp:156`
- `org_kde_kwin_contrast_set_region` — `upstream/kwayland/src/client/contrast.cpp:146`
- `org_kde_kwin_contrast_set_saturation` — `upstream/kwayland/src/client/contrast.cpp:161`
- `org_kde_kwin_contrast_unset_frost` — `upstream/kwayland/src/client/contrast.cpp:173`
- `org_kde_kwin_dpms` — `upstream/kwayland/src/client/dpms.h:13`
- `org_kde_kwin_dpms_add_listener` — `upstream/kwayland/src/client/dpms.cpp:182`
- `org_kde_kwin_dpms_listener` — `upstream/kwayland/src/client/dpms.cpp:112`
- `org_kde_kwin_dpms_manager` — `upstream/kwayland/src/client/dpms.h:14`
- `org_kde_kwin_dpms_manager_destroy` — `upstream/kwayland/src/client/dpms.cpp:21`
- `org_kde_kwin_dpms_manager_get` — `upstream/kwayland/src/client/dpms.cpp:73`
- `org_kde_kwin_dpms_release` — `upstream/kwayland/src/client/dpms.cpp:97`
- `org_kde_kwin_dpms_set` — `upstream/kwayland/src/client/dpms.cpp:245`
- `org_kde_kwin_fake_input` — `upstream/kwayland/src/client/registry.h:27`
- `org_kde_kwin_fake_input_authenticate` — `upstream/kwayland/src/client/fakeinput.cpp:76`
- `org_kde_kwin_fake_input_axis` — `upstream/kwayland/src/client/fakeinput.cpp:166`
- `org_kde_kwin_fake_input_button` — `upstream/kwayland/src/client/fakeinput.cpp:114`
- `org_kde_kwin_fake_input_destroy` — `upstream/kwayland/src/client/fakeinput.cpp:24`
- `org_kde_kwin_fake_input_keyboard_key` — `upstream/kwayland/src/client/fakeinput.cpp:206`
- `org_kde_kwin_fake_input_pointer_motion` — `upstream/kwayland/src/client/fakeinput.cpp:82`
- `org_kde_kwin_fake_input_pointer_motion_absolute` — `upstream/kwayland/src/client/fakeinput.cpp:92`
- `org_kde_kwin_fake_input_touch_cancel` — `upstream/kwayland/src/client/fakeinput.cpp:190`
- `org_kde_kwin_fake_input_touch_down` — `upstream/kwayland/src/client/fakeinput.cpp:172`
- `org_kde_kwin_fake_input_touch_frame` — `upstream/kwayland/src/client/fakeinput.cpp:196`
- `org_kde_kwin_fake_input_touch_motion` — `upstream/kwayland/src/client/fakeinput.cpp:178`
- `org_kde_kwin_fake_input_touch_up` — `upstream/kwayland/src/client/fakeinput.cpp:184`
- `org_kde_kwin_outputdevice` — `upstream/kwayland/src/client/registry.h:310`
- `org_kde_kwin_shadow` — `upstream/kwayland/src/client/shadow.h:18`
- `org_kde_kwin_shadow_attach_` — `upstream/kwayland/src/client/shadow.cpp:159`
- `org_kde_kwin_shadow_commit` — `upstream/kwayland/src/client/shadow.cpp:150`
- `org_kde_kwin_shadow_destroy` — `upstream/kwayland/src/client/shadow.cpp:102`
- `org_kde_kwin_shadow_manager` — `upstream/kwayland/src/client/shadow.h:19`
- `org_kde_kwin_shadow_manager_create` — `upstream/kwayland/src/client/shadow.cpp:75`
- `org_kde_kwin_shadow_manager_destroy` — `upstream/kwayland/src/client/shadow.cpp:24`
- `org_kde_kwin_shadow_manager_unset` — `upstream/kwayland/src/client/shadow.cpp:86`
- `org_kde_kwin_shadow_set_bottom_offset` — `upstream/kwayland/src/client/shadow.cpp:144`
- `org_kde_kwin_shadow_set_left_offset` — `upstream/kwayland/src/client/shadow.cpp:141`
- `org_kde_kwin_shadow_set_right_offset` — `upstream/kwayland/src/client/shadow.cpp:143`
- `org_kde_kwin_shadow_set_top_offset` — `upstream/kwayland/src/client/shadow.cpp:142`
- `org_kde_kwin_slide` — `upstream/kwayland/src/client/slide.h:14`
- `org_kde_kwin_slide_commit` — `upstream/kwayland/src/client/slide.cpp:150`
- `org_kde_kwin_slide_manager` — `upstream/kwayland/src/client/slide.h:13`
- `org_kde_kwin_slide_manager_create` — `upstream/kwayland/src/client/slide.cpp:83`
- `org_kde_kwin_slide_manager_destroy` — `upstream/kwayland/src/client/slide.cpp:22`
- `org_kde_kwin_slide_manager_unset` — `upstream/kwayland/src/client/slide.cpp:93`
- `org_kde_kwin_slide_release` — `upstream/kwayland/src/client/slide.cpp:101`
- `org_kde_kwin_slide_set_location` — `upstream/kwayland/src/client/slide.cpp:155`
- `org_kde_kwin_slide_set_offset` — `upstream/kwayland/src/client/slide.cpp:160`
- `wl_buffer` — `upstream/kwayland/src/client/blur.h:18`
- `wl_compositor` — `upstream/kwayland/src/client/registry.h:15`
- `wl_data_device_manager` — `upstream/kwayland/src/client/registry.cpp:104`
- `wl_display` — `upstream/kwayland/src/client/registry.h:17`
- `wl_fixes` — `upstream/kwayland/src/client/registry.cpp:498`
- `wl_output` — `upstream/kwayland/src/client/output.h:15`
- `wl_registry` — `upstream/kwayland/src/client/registry.h:19`
- `wl_seat` — `upstream/kwayland/src/client/seat.h:13`
- `wl_shell` — `upstream/kwayland/src/client/registry.cpp:132`
- `wl_shm` — `upstream/kwayland/src/client/registry.h:22`
- `wl_subcompositor` — `upstream/kwayland/src/client/registry.cpp:139`
- `wl_surface` — `upstream/kwayland/src/client/shell.h:16`
- `wl_text_input_manager` — `upstream/kwayland/src/client/registry.cpp:209`
- `xdg_surface_v6` — `upstream/kwayland/src/client/xdgshell_v6.cpp:214`
- `xdg_wm_base` — `upstream/kwayland/src/client/registry.cpp:293`
- `zwp_confined_pointer_v1` — `upstream/kwayland/src/client/pointerconstraints.h:15`
- `zwp_idle_inhibit_manager_v1` — `upstream/kwayland/src/client/registry.h:45`
- `zwp_idle_inhibitor_v1` — `upstream/kwayland/src/client/idleinhibit.h:14`
- `zwp_locked_pointer_v1` — `upstream/kwayland/src/client/pointerconstraints.h:14`
- `zwp_pointer_constraints_v1` — `upstream/kwayland/src/client/registry.h:42`
- `zwp_pointer_gesture_pinch_v1` — `upstream/kwayland/src/client/pointergestures.h:16`
- `zwp_pointer_gesture_swipe_v1` — `upstream/kwayland/src/client/pointergestures.h:15`
- `zwp_pointer_gestures_v1` — `upstream/kwayland/src/client/registry.h:41`
- `zwp_relative_pointer_manager_v1` — `upstream/kwayland/src/client/registry.h:40`
- `zwp_relative_pointer_v1` — `upstream/kwayland/src/client/relativepointer.h:14`
- `zwp_text_input_manager_v2` — `upstream/kwayland/src/client/registry.h:25`
- `zwp_text_input_v2` — `upstream/kwayland/src/client/textinput.h:34`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/kwayland/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed compositor role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:37`
