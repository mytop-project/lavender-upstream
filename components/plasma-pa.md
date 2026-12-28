# plasma-pa

Pinned source v6.8.4 from annotated tag object `380a7985cb9cec4c507073a10b6386840b0daa6e`, which resolves to commit `d64cff2e4ed752efef693952a9449cacc78d7489` in [the upstream repository](https://invent.kde.org/plasma/plasma-pa/-/tree/d64cff2e4ed752efef693952a9449cacc78d7489).

Imported by `60dbda035dbc4dcbb39cba8b8eada3bc6680bc0e` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `d2f8aa2cb277dade7e8096db0a83eb8427bd88d8`. Manifest entry `MANIFEST.md:62`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:62`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-pa/autotests/CMakeLists.txt:1`
- `BSD-3-Clause` — `upstream/plasma-pa/appiumtests/CMakeLists.txt:2`
- `CC0-1.0` — `upstream/plasma-pa/src/qml/org.freedesktop.DBus.Properties.xml:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-pa/applet/main.qml:4`
- `GPL-2.0-or-later` — `upstream/plasma-pa/appiumtests/applettest.py:5`
- `GPL-3.0-or-later` — `upstream/plasma-pa/src/globalconfig.kcfg:5`
- `LGPL-2.0-only` — `upstream/plasma-pa/src/soundthemeconfig.h:5`
- `LGPL-2.0-or-later` — `upstream/plasma-pa/applet/HorizontalStackView.qml:3`
- `LGPL-2.1-only` — `upstream/plasma-pa/src/gconfitem.h:7`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-pa/src/audioicon.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:62`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(CanberraPulse_LIBRARY canberra-pulse PATH_SUFFIXES libcanberra libcanberra-${Canberra_VERSION} )` — `upstream/plasma-pa/cmake/FindCanberraPulse.cmake:12`
- `find_package(Canberra REQUIRED)` — `upstream/plasma-pa/CMakeLists.txt:61`
- `find_package(Canberra)` — `upstream/plasma-pa/cmake/FindCanberraPulse.cmake:10`
- `find_package(CanberraPulse)` — `upstream/plasma-pa/CMakeLists.txt:69`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-pa/CMakeLists.txt:18`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons Declarative GlobalAccel StatusNotifierItem I18n KCMUtils Svg DBusAddons )` — `upstream/plasma-pa/CMakeLists.txt:47`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/plasma-pa/CMakeLists.txt:106`
- `find_package(KF6ItemModels CONFIG)` — `upstream/plasma-pa/CMakeLists.txt:98`
- `find_package(KF6Kirigami ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-pa/CMakeLists.txt:84`
- `find_package(KF6KirigamiAddons CONFIG)` — `upstream/plasma-pa/CMakeLists.txt:91`
- `find_package(KF6PulseAudioQt 1.6.0 REQUIRED)` — `upstream/plasma-pa/CMakeLists.txt:62`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-pa/CMakeLists.txt:59`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED COMPONENTS Core Gui DBus Quick Widgets )` — `upstream/plasma-pa/CMakeLists.txt:40`
- `find_package(SoundThemeFreedesktop)` — `upstream/plasma-pa/CMakeLists.txt:76`
- `pkg_check_modules(GIO gio-2.0 REQUIRED IMPORTED_TARGET)` — `upstream/plasma-pa/CMakeLists.txt:67`
- `pkg_check_modules(LIBPULSE libpulse REQUIRED IMPORTED_TARGET)` — `upstream/plasma-pa/CMakeLists.txt:64`
- `pkg_check_modules(LIBPULSE_MAINLOOP libpulse-mainloop-glib REQUIRED IMPORTED_TARGET)` — `upstream/plasma-pa/CMakeLists.txt:65`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-pa/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-pa/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/plasma-pa/src/kded/audioshortcutsservice.cpp:294`
- `org.freedesktop.DBus.Properties.h` — `upstream/plasma-pa/src/qml/dbusinterface.cpp:8`
- `org.kde.kded6` — `upstream/plasma-pa/src/qml/globalservice.cpp:61`
- `org.kde.kglobalaccel` — `upstream/plasma-pa/src/qml/globalservice.cpp:53`
- `org.kde.kglobalaccel.Component` — `upstream/plasma-pa/src/qml/globalservice.cpp:53`
- `org.kde.osdService` — `upstream/plasma-pa/src/dbus/osdService.xml:4`
- `org.kde.plasmashell` — `upstream/plasma-pa/src/qml/globalservice.cpp:15`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:62`
