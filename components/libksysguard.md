# libksysguard

Pinned source v6.8.4 from annotated tag object `98e10c7a2fe51b5129858e42e750345b54dbc4d8`, which resolves to commit `5339c7dfe2c12f2975510c36bcda90200d28ca30` in [the upstream repository](https://invent.kde.org/plasma/libksysguard/-/tree/5339c7dfe2c12f2975510c36bcda90200d28ca30).

Imported by `5637714879b0a7315eade9ac775ba74b868a5b95` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `5a007cdc9051ee27eae1fda2dda34cb6bfdc2856`. Manifest entry `MANIFEST.md:43`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:43`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/libksysguard/cmake/FindSensors.cmake:1`
- `BSD-3-Clause` — `upstream/libksysguard/cmake/FindNL.cmake:1`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/libksysguard/processcore/enums.h:4`
- `LGPL-2.0-or-later` — `upstream/libksysguard/formatter/Unit.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/libksysguard/autotests/formattertest.cpp:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:43`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `FIND_LIBRARY(SENSORS_LIBRARIES NAMES sensors)` — `upstream/libksysguard/cmake/FindSensors.cmake:13`
- `find_library(Libcap_LIBRARIES NAMES cap DOC "The cap (capabilities)` — `upstream/libksysguard/cmake/FindLibcap.cmake:20`
- `find_library(Libdrm_LIBRARY NAMES drm HINTS ${PKG_Libdrm_LIBRARY_DIRS} )` — `upstream/libksysguard/cmake/FindLibdrm.cmake:61`
- `find_library(NL1_LIBRARY NAMES nl PATH_SUFFIXES lib64 lib HINTS "${NL1_LIBDIR}" PATHS $(SEARCHPATHS)` — `upstream/libksysguard/cmake/FindNL.cmake:102`
- `find_library(NL3_LIBRARY NAMES nl-3 nl PATH_SUFFIXES lib64 lib HINTS "${NL3_libnl-3.0_LIBDIR}" "${NL2_LIBDIR}" PATHS $(SEARCHPATHS)` — `upstream/libksysguard/cmake/FindNL.cmake:50`
- `find_library(NLROUTE_LIBRARY NAMES nl-route-3 nl-route PATH_SUFFIXES lib64 lib HINTS "${NL3_libnl-route-3.0_LIBDIR}" "${NL2_LIBDIR}" PATHS $(SEARCHPATHS)` — `upstream/libksysguard/cmake/FindNL.cmake:61`
- `find_library(PCAP_LIBRARY NAMES pcap HINTS ${PCAP_ROOT_DIR}/lib )` — `upstream/libksysguard/cmake/Findlibpcap.cmake:36`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/libksysguard/CMakeLists.txt:12`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons Config I18n Auth Service Package NewStuff Solid)` — `upstream/libksysguard/CMakeLists.txt:36`
- `find_package(Libcap)` — `upstream/libksysguard/CMakeLists.txt:70`
- `find_package(Libdrm REQUIRED)` — `upstream/libksysguard/CMakeLists.txt:89`
- `find_package(NL)` — `upstream/libksysguard/CMakeLists.txt:54`
- `find_package(PkgConfig)` — `upstream/libksysguard/cmake/FindNL.cmake:28`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED CONFIG COMPONENTS DBus Network Widgets Qml Quick)` — `upstream/libksysguard/CMakeLists.txt:34`
- `find_package(Sensors)` — `upstream/libksysguard/CMakeLists.txt:77`
- `find_package(Threads)` — `upstream/libksysguard/cmake/Findlibpcap.cmake:54`
- `find_package(UDev)` — `upstream/libksysguard/CMakeLists.txt:82`
- `find_package(ZLIB REQUIRED)` — `upstream/libksysguard/CMakeLists.txt:38`
- `find_package(libpcap)` — `upstream/libksysguard/CMakeLists.txt:60`
- `pkg_check_modules(NL3 libnl-3.0 libnl-route-3.0)` — `upstream/libksysguard/cmake/FindNL.cmake:29`
- `pkg_check_modules(PKG_Libdrm QUIET libdrm)` — `upstream/libksysguard/cmake/FindLibdrm.cmake:50`
- `pkg_search_module(NL1 libnl-1)` — `upstream/libksysguard/cmake/FindNL.cmake:93`
- `pkg_search_module(NL2 libnl-2.0)` — `upstream/libksysguard/cmake/FindNL.cmake:31`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/libksysguard/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/libksysguard/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.kde.KSysGuardDaemon` — `upstream/libksysguard/sensors/org.kde.KSysGuardDaemon.xml:3`
- `org.kde.ksystemstats1` — `upstream/libksysguard/systemstats/DBusInterface.h:16`
- `org.kde.ksystemstats1.h` — `upstream/libksysguard/systemstats/DBusInterface.h:9`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:43`
