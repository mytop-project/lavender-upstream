# ksystemstats

Pinned source v6.8.4 from annotated tag object `9dcbaf8bd3829f11bcd9806e25bea8ec416b40da`, which resolves to commit `a22dd3853bd8ef15a5fc2b822d8e4565d3e17cb5` in [the upstream repository](https://invent.kde.org/plasma/ksystemstats/-/tree/a22dd3853bd8ef15a5fc2b822d8e4565d3e17cb5).

Imported by `976883f372a92393e8d0e3f70f15d94a9f37de95` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `e56461a7e168a66b68f8cd17685ddc33754e73e7`. Manifest entry `MANIFEST.md:34`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:34`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/ksystemstats/CMakeLists.txt:1`
- `BSD-3-Clause` — `upstream/ksystemstats/cmake/FindNL.cmake:1`
- `CC0-1.0` — `upstream/ksystemstats/plugins/Messages.sh:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/ksystemstats/src/client.h:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/ksystemstats/plugins/osinfo/osinfo.cpp:131`
- `KDE Plasma` — `upstream/ksystemstats/plugins/osinfo/osinfo.cpp:129`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `FIND_LIBRARY(DEVINFO_LIBRARIES NAMES devinfo)` — `upstream/ksystemstats/cmake/FindDevinfo.cmake:13`
- `FIND_LIBRARY(SENSORS_LIBRARIES NAMES sensors)` — `upstream/ksystemstats/cmake/FindSensors.cmake:13`
- `find_library(NL1_LIBRARY NAMES nl PATH_SUFFIXES lib64 lib HINTS "${NL1_LIBDIR}" PATHS $(SEARCHPATHS)` — `upstream/ksystemstats/cmake/FindNL.cmake:102`
- `find_library(NL3_LIBRARY NAMES nl-3 nl PATH_SUFFIXES lib64 lib HINTS "${NL3_libnl-3.0_LIBDIR}" "${NL2_LIBDIR}" PATHS $(SEARCHPATHS)` — `upstream/ksystemstats/cmake/FindNL.cmake:50`
- `find_library(NLROUTE_LIBRARY NAMES nl-route-3 nl-route PATH_SUFFIXES lib64 lib HINTS "${NL3_libnl-route-3.0_LIBDIR}" "${NL2_LIBDIR}" PATHS $(SEARCHPATHS)` — `upstream/ksystemstats/cmake/FindNL.cmake:61`
- `find_package(Devinfo)` — `upstream/ksystemstats/CMakeLists.txt:79`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/ksystemstats/CMakeLists.txt:14`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons Solid KIO Crash)` — `upstream/ksystemstats/CMakeLists.txt:33`
- `find_package(KF6NetworkManagerQt ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/ksystemstats/CMakeLists.txt:39`
- `find_package(KSysGuard ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/ksystemstats/CMakeLists.txt:34`
- `find_package(Libcap)` — `upstream/ksystemstats/CMakeLists.txt:71`
- `find_package(NL)` — `upstream/ksystemstats/CMakeLists.txt:65`
- `find_package(PkgConfig)` — `upstream/ksystemstats/cmake/FindNL.cmake:28`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Test)` — `upstream/ksystemstats/CMakeLists.txt:32`
- `find_package(Sensors)` — `upstream/ksystemstats/CMakeLists.txt:58`
- `find_package(UDev)` — `upstream/ksystemstats/CMakeLists.txt:86`
- `pkg_check_modules(NL3 libnl-3.0 libnl-route-3.0)` — `upstream/ksystemstats/cmake/FindNL.cmake:29`
- `pkg_search_module(NL1 libnl-1)` — `upstream/ksystemstats/cmake/FindNL.cmake:93`
- `pkg_search_module(NL2 libnl-2.0)` — `upstream/ksystemstats/cmake/FindNL.cmake:31`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/ksystemstats/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/ksystemstats/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/ksystemstats/plugins/osinfo/osinfo.cpp:169`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:34`
