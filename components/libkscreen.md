# libkscreen

Pinned source v6.8.4 from annotated tag object `66e86e8b0f19a77926333d31c107ea3f241f5686`, which resolves to commit `75c95403e97e1e2d90eefadcee4bf3a064ab6039` in [the upstream repository](https://invent.kde.org/plasma/libkscreen/-/tree/75c95403e97e1e2d90eefadcee4bf3a064ab6039).

Imported by `ac4aa2c3c390334b8e6bf1b5b53f8b3610e13bd0` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `28eecb52926704350e27a0ab2d998fca4a1b0cbd`. Manifest entry `MANIFEST.md:42`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-or-later, LGPL-2.1-or-later. `MANIFEST.md:42`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/libkscreen/src/libdpms/CMakeLists.txt:1`
- `GPL-2.0-or-later` — `upstream/libkscreen/tests/testplugandplay.cpp:4`
- `LGPL-2.1-or-later` — `upstream/libkscreen/src/edid.h:5`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:42`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/libkscreen/CMakeLists.txt:13`
- `find_package(PlasmaWaylandProtocols 1.23 CONFIG)` — `upstream/libkscreen/CMakeLists.txt:38`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core DBus Gui Test WaylandClient)` — `upstream/libkscreen/CMakeLists.txt:32`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/libkscreen/CMakeLists.txt:34`
- `find_package(Wayland 1.24 COMPONENTS Client)` — `upstream/libkscreen/CMakeLists.txt:41`
- `find_package(WaylandScanner)` — `upstream/libkscreen/CMakeLists.txt:36`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QDBusMessage message = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/libkscreen/src/doctor/doctor.cpp:176`
- `QStringLiteral("org.kde.KWin"),` — `upstream/libkscreen/src/doctor/doctor.cpp:178`
- `kde_output_device_mode_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:96`
- `kde_output_device_registry_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:26`
- `kde_output_device_registry_v2_output` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:39`
- `kde_output_device_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:39`
- `kde_output_device_v2_capabilities` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:105`
- `kde_output_device_v2_current_mode` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:96`
- `kde_output_device_v2_done` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:98`
- `kde_output_device_v2_edid` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:100`
- `kde_output_device_v2_eisa_id` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:104`
- `kde_output_device_v2_enabled` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:101`
- `kde_output_device_v2_geometry` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:88`
- `kde_output_device_v2_mode` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:97`
- `kde_output_device_v2_overscan` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:106`
- `kde_output_device_v2_scale` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:99`
- `kde_output_device_v2_serial_number` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:103`
- `kde_output_device_v2_uuid` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:102`
- `new OrgKdeKWinTabletModeManagerInterface(QStringLiteral("org.kde.KWin"), QStringLiteral("/org/kde/KWin"), QDBusConnection::sessionBus(), this);` — `upstream/libkscreen/backends/kwayland/waylandconfig.cpp:61`
- `org_kde_kwin_dpms` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:20`
- `org_kde_kwin_dpms_done` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:51`
- `org_kde_kwin_dpms_manager` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:81`
- `org_kde_kwin_dpms_mode` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:46`
- `org_kde_kwin_dpms_supported` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:41`

## Wayland interfaces

Observed protocol and interface identifiers from source and XML. Server advertisement and exercised clients remain unverified.

- `kde_mode_list_v2_add_cvt` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:452`
- `kde_mode_list_v2_add_mode` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:472`
- `kde_mode_list_v2_destroy` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:475`
- `kde_mode_list_v2_get_version` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:451`
- `kde_mode_list_v2_set_reduced_blanking` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:471`
- `kde_mode_list_v2_set_refresh_rate` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:470`
- `kde_mode_list_v2_set_resolution` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:469`
- `kde_output_configuration_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputmanagement.h:20`
- `kde_output_configuration_v2_applied` — `upstream/libkscreen/backends/kwayland/waylandoutputmanagement.h:32`
- `kde_output_configuration_v2_failed` — `upstream/libkscreen/backends/kwayland/waylandoutputmanagement.h:33`
- `kde_output_configuration_v2_failure_reason` — `upstream/libkscreen/backends/kwayland/waylandoutputmanagement.h:34`
- `kde_output_configuration_v2_get_version` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:367`
- `kde_output_device_mode_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:96`
- `kde_output_device_mode_v2_cvt` — `upstream/libkscreen/backends/kwayland/waylandoutputdevicemode.h:43`
- `kde_output_device_mode_v2_destroy` — `upstream/libkscreen/backends/kwayland/waylandoutputdevicemode.cpp:30`
- `kde_output_device_mode_v2_flags` — `upstream/libkscreen/backends/kwayland/waylandoutputdevicemode.h:42`
- `kde_output_device_mode_v2_preferred` — `upstream/libkscreen/backends/kwayland/waylandoutputdevicemode.h:40`
- `kde_output_device_mode_v2_refresh` — `upstream/libkscreen/backends/kwayland/waylandoutputdevicemode.h:39`
- `kde_output_device_mode_v2_removed` — `upstream/libkscreen/backends/kwayland/waylandoutputdevicemode.h:41`
- `kde_output_device_mode_v2_size` — `upstream/libkscreen/backends/kwayland/waylandoutputdevicemode.h:38`
- `kde_output_device_registry_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:26`
- `kde_output_device_registry_v2_destroy` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.cpp:38`
- `kde_output_device_registry_v2_output` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:39`
- `kde_output_device_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:39`
- `kde_output_device_v2_abm_level` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:134`
- `kde_output_device_v2_auto_brightness` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:130`
- `kde_output_device_v2_auto_rotate_policy` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:113`
- `kde_output_device_v2_automatic_max_bits_per_color_limit` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:126`
- `kde_output_device_v2_brightness` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:119`
- `kde_output_device_v2_brightness_metadata` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:115`
- `kde_output_device_v2_brightness_overrides` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:116`
- `kde_output_device_v2_capabilities` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:105`
- `kde_output_device_v2_color_power_tradeoff` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:120`
- `kde_output_device_v2_color_profile_source` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:118`
- `kde_output_device_v2_current_mode` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:96`
- `kde_output_device_v2_ddc_ci_allowed` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:123`
- `kde_output_device_v2_dimming` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:121`
- `kde_output_device_v2_done` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:98`
- `kde_output_device_v2_edid` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:100`
- `kde_output_device_v2_edr_policy` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:127`
- `kde_output_device_v2_eisa_id` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:104`
- `kde_output_device_v2_enabled` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:101`
- `kde_output_device_v2_geometry` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:88`
- `kde_output_device_v2_hdr_color_profile_source` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:133`
- `kde_output_device_v2_hdr_icc_profile_path` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:132`
- `kde_output_device_v2_high_dynamic_range` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:110`
- `kde_output_device_v2_icc_profile_path` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:114`
- `kde_output_device_v2_max_bits_per_color` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:124`
- `kde_output_device_v2_max_bits_per_color_range` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:125`
- `kde_output_device_v2_mode` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:97`
- `kde_output_device_v2_name` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:109`
- `kde_output_device_v2_overscan` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:106`
- `kde_output_device_v2_priority` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:129`
- `kde_output_device_v2_removed` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:131`
- `kde_output_device_v2_replication_source` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:122`
- `kde_output_device_v2_rgb_range` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:108`
- `kde_output_device_v2_scale` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:99`
- `kde_output_device_v2_sdr_brightness` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:111`
- `kde_output_device_v2_sdr_gamut_wideness` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:117`
- `kde_output_device_v2_serial_number` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:103`
- `kde_output_device_v2_sharpness` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:128`
- `kde_output_device_v2_uuid` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:102`
- `kde_output_device_v2_vrr_policy` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:107`
- `kde_output_device_v2_wide_color_gamut` — `upstream/libkscreen/backends/kwayland/waylandoutputdevice.h:112`
- `kde_output_management_v2` — `upstream/libkscreen/backends/kwayland/waylandoutputmanagement.h:39`
- `kde_output_management_v2_destroy` — `upstream/libkscreen/backends/kwayland/waylandoutputmanagement.cpp:18`
- `org_kde_kwin_dpms` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:20`
- `org_kde_kwin_dpms_done` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:51`
- `org_kde_kwin_dpms_manager` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:81`
- `org_kde_kwin_dpms_mode` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:46`
- `org_kde_kwin_dpms_supported` — `upstream/libkscreen/src/libdpms/waylanddpmshelper.cpp:41`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.KWin` — `upstream/libkscreen/src/doctor/doctor.cpp:176`
- `org.kde.KWin.TabletModeManager` — `upstream/libkscreen/backends/kwayland/org.kde.KWin.TabletModeManager.xml:3`

## Disposition

`fork-later` — Review adaptation of the proposed system backend (mytop-system) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:42`
