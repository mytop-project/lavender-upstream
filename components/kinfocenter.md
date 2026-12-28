# kinfocenter

Pinned source v6.8.4 from annotated tag object `cbce5f78079d3230e38741b5b46a7492c5df49f7`, which resolves to commit `d3896473584bce73b3de3db8d4aab691342b8a80` in [the upstream repository](https://invent.kde.org/plasma/kinfocenter/-/tree/d3896473584bce73b3de3db8d4aab691342b8a80).

Imported by `b9c4a5c813574e87bba4995f0528450a7faf0253` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `df73715fbb9aaeaa7a6e8706e653f9aecee4b8bd`. Manifest entry `MANIFEST.md:26`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, FSFAP, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.1-or-later, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:26`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/kinfocenter/cmake/Findip.cmake:6`
- `BSD-3-Clause` — `upstream/kinfocenter/src/Messages.sh:2`
- `CC0-1.0` — `upstream/kinfocenter/kcms/cpu/kcm_cpu.json.license:1`
- `FSFAP` — `upstream/kinfocenter/org.kde.kinfocenter.appdata.xml:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kinfocenter/src/CommandOutputContext.h:2`
- `GPL-2.0-or-later` — `upstream/kinfocenter/kcms/energy/kcm.cpp:4`
- `LGPL-2.1-or-later` — `upstream/kinfocenter/kcms/energy/statisticsprovider.h:4`
- `LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kinfocenter/logo.png.license:1`
- `MIT` — `upstream/kinfocenter/appiumtests/kinfocenter_appiumtests.py:6`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:26`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(USB1_LIBRARY NAMES ${PC_LIBUSB1_LIBRARIES} usb-1.0 HINTS ${PC_LIBUSB1_LIBRARY_DIRS} )` — `upstream/kinfocenter/cmake/FindUSB1.cmake:27`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kinfocenter/CMakeLists.txt:9`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons I18n KCMUtils KIO Service Solid Auth )` — `upstream/kinfocenter/CMakeLists.txt:37`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/kinfocenter/CMakeLists.txt:63`
- `find_package(PkgConfig)` — `upstream/kinfocenter/CMakeLists.txt:48`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Graphs Gui Qml Widgets )` — `upstream/kinfocenter/CMakeLists.txt:29`
- `find_package(SystemSettings QUIET)` — `upstream/kinfocenter/CMakeLists.txt:70`
- `find_package(UDev REQUIRED COMPONENTS UDev)` — `upstream/kinfocenter/CMakeLists.txt:53`
- `find_package(USB1 MODULE)` — `upstream/kinfocenter/kcms/CMakeLists.txt:25`
- `find_package(aha)` — `upstream/kinfocenter/kcms/network/CMakeLists.txt:7`
- `find_package(clinfo)` — `upstream/kinfocenter/kcms/opencl/CMakeLists.txt:6`
- `find_package(di-edid-decode)` — `upstream/kinfocenter/kcms/edid/CMakeLists.txt:4`
- `find_package(dmidecode)` — `upstream/kinfocenter/kcms/memory/CMakeLists.txt:5`
- `find_package(eglinfo)` — `upstream/kinfocenter/kcms/egl/CMakeLists.txt:4`
- `find_package(fwupdmgr)` — `upstream/kinfocenter/kcms/firmware_security/CMakeLists.txt:4`
- `find_package(glxinfo)` — `upstream/kinfocenter/kcms/glx/CMakeLists.txt:4`
- `find_package(ip)` — `upstream/kinfocenter/kcms/network/CMakeLists.txt:4`
- `find_package(libva-utils)` — `upstream/kinfocenter/kcms/vaapi/CMakeLists.txt:4`
- `find_package(lsblk)` — `upstream/kinfocenter/kcms/block_devices/CMakeLists.txt:4`
- `find_package(lscpu)` — `upstream/kinfocenter/kcms/cpu/CMakeLists.txt:4`
- `find_package(lspci)` — `upstream/kinfocenter/kcms/pci/CMakeLists.txt:19`
- `find_package(pciconf)` — `upstream/kinfocenter/kcms/pci/CMakeLists.txt:13`
- `find_package(pipewire)` — `upstream/kinfocenter/kcms/audio_information/CMakeLists.txt:4`
- `find_package(sensors)` — `upstream/kinfocenter/kcms/sensors/CMakeLists.txt:4`
- `find_package(vulkaninfo)` — `upstream/kinfocenter/kcms/vulkan/CMakeLists.txt:4`
- `find_package(wayland-info)` — `upstream/kinfocenter/kcms/wayland/CMakeLists.txt:4`
- `find_package(xdpyinfo)` — `upstream/kinfocenter/kcms/xserver/CMakeLists.txt:4`
- `pkg_check_modules(PC_LIBUSB1 QUIET libusb-1.0)` — `upstream/kinfocenter/cmake/FindUSB1.cmake:16`
- `pkg_check_modules(egl REQUIRED IMPORTED_TARGET egl)` — `upstream/kinfocenter/CMakeLists.txt:50`
- `pkg_check_modules(libdrm REQUIRED IMPORTED_TARGET libdrm)` — `upstream/kinfocenter/CMakeLists.txt:49`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `{QStringLiteral("org.kde.KWin"), QStringLiteral("/KWin"), QStringLiteral("supportInformation")},` — `upstream/kinfocenter/kcms/kwinsupportinfo/main.cpp:22`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kinfocenter/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.Avahi` — `upstream/kinfocenter/kcms/samba/ksambasharemodel.cpp:90`
- `org.freedesktop.Avahi.Server` — `upstream/kinfocenter/kcms/samba/org.freedesktop.Avahi.Server.xml:8`
- `org.freedesktop.DBus.Properties` — `upstream/kinfocenter/kcms/energy/statisticsprovider.cpp:172`
- `org.freedesktop.UPower` — `upstream/kinfocenter/kcms/energy/statisticsprovider.cpp:170`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:26`
