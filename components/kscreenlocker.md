# kscreenlocker

Pinned source v6.8.4 from annotated tag object `ad7f99804d9793c9ee12a2b36a6564ceeecb5c4a`, which resolves to commit `fbed7412bdd57a6232835537848bccad84f77e99` in [the upstream repository](https://invent.kde.org/plasma/kscreenlocker/-/tree/fbed7412bdd57a6232835537848bccad84f77e99).

Imported by `6fdfc96ce29bd817062376654cbe7bb573693e16` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `05a1c30175eea1e39c120d54407d5615ad956c21`. Manifest entry `MANIFEST.md:32`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:32`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/kscreenlocker/greeter/Messages.sh:2`
- `BSD-3-Clause` — `upstream/kscreenlocker/cmake/Findloginctl.cmake:4`
- `CC0-1.0` — `upstream/kscreenlocker/greeter/worker/org.kde.plasma.screenlocker.xml:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kscreenlocker/settings/shell_integration.h:5`
- `GPL-2.0-or-later` — `upstream/kscreenlocker/logind.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kscreenlocker/greeter/pamauthenticator.h:5`
- `LGPL-2.1-or-later` — `upstream/kscreenlocker/kcm/ui/DurationPromptDialog.qml:5`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE Plasma` — `upstream/kscreenlocker/greeter/main.cpp:102`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(DL_LIBRARY dl)` — `upstream/kscreenlocker/cmake/FindPAM.cmake:15`
- `find_library(PAM_LIBRARY pam)` — `upstream/kscreenlocker/cmake/FindPAM.cmake:14`
- `find_package(ConsoleKit)` — `upstream/kscreenlocker/CMakeLists.txt:63`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kscreenlocker/CMakeLists.txt:15`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Crash KCMUtils KIO GlobalAccel I18n IdleTime Notifications Solid WindowSystem XmlGui Svg )` — `upstream/kscreenlocker/CMakeLists.txt:35`
- `find_package(KF6Screen REQUIRED)` — `upstream/kscreenlocker/CMakeLists.txt:52`
- `find_package(LayerShellQt REQUIRED)` — `upstream/kscreenlocker/CMakeLists.txt:51`
- `find_package(PAM REQUIRED)` — `upstream/kscreenlocker/CMakeLists.txt:80`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/kscreenlocker/CMakeLists.txt:49`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS DBus Widgets Quick Test)` — `upstream/kscreenlocker/CMakeLists.txt:33`
- `find_package(loginctl)` — `upstream/kscreenlocker/CMakeLists.txt:54`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kscreenlocker/CMakeLists.txt:1`

- `{QStringLiteral("/component/kwin"), QRegularExpression(QStringLiteral("view_zoom_in|view_zoom_out|view_actual_size"))},` — `upstream/kscreenlocker/globalaccel.cpp:37`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kscreenlocker/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus` — `upstream/kscreenlocker/logind.cpp:55`
- `org.freedesktop.DBus.Properties` — `upstream/kscreenlocker/logind.cpp:27`
- `org.freedesktop.ScreenSaver` — `upstream/kscreenlocker/interface.cpp:90`
- `org.kde.Solid.PowerManagement` — `upstream/kscreenlocker/ksldapp.cpp:269`
- `org.kde.Solid.PowerManagement.PolicyAgent` — `upstream/kscreenlocker/dbus/kf6_org.kde.Solid.PowerManagement.PolicyAgent.xml:3`
- `org.kde.plasma.screenlocker` — `upstream/kscreenlocker/greeter/worker/main.cpp:387`
- `org.kde.plasma.screenlocker.worker` — `upstream/kscreenlocker/greeter/worker/org.kde.plasma.screenlocker.worker.xml:12`
- `org.kde.screensaver` — `upstream/kscreenlocker/interface.cpp:92`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed compositor role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:32`
