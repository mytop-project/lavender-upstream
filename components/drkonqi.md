# drkonqi

Pinned source v6.8.4 from annotated tag object `8aa1e75e3922cff585c2f0894a4c87b71cb8a011`, which resolves to commit `3a31b33cfffb111efc72413a4c95e1204bed66bc` in [the upstream repository](https://invent.kde.org/plasma/drkonqi/-/tree/3a31b33cfffb111efc72413a4c95e1204bed66bc).

Imported by `b20352f25e6a47f211a2344d92582808ee7cf43d` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `89d3f7c858dab3f4ab1ba7f64928228d074bef76`. Manifest entry `MANIFEST.md:18`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.1-only, LGPL-3.0-only, LGPL-3.0-or-later, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:18`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/drkonqi/src/main.cpp:7`
- `BSD-3-Clause` — `upstream/drkonqi/src/Messages.sh:2`
- `CC0-1.0` — `upstream/drkonqi/src/systemd/org.freedesktop.systemd1.Unit.xml:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/drkonqi/src/safe_strerror.h:1`
- `GPL-2.0-or-later` — `upstream/drkonqi/src/drkonqi.h:5`
- `GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/drkonqi/src/core/metadata.h:1`
- `LGPL-2.0-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/drkonqi/src/systemd/dbustypes.h:5`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/drkonqi/src/tests/lsb_release_double.c:4`
- `LGPL-3.0-or-later` — `upstream/drkonqi/logo.png.license:1`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/drkonqi/src/qml/SentPage.qml:32`
- `Konqi` — `upstream/drkonqi/src/org.kde.drkonqi.desktop.cmake:5`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package( KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS GuiAddons I18n CoreAddons Config Service JobWidgets KIO Crash)` — `upstream/drkonqi/CMakeLists.txt:56`
- `find_package(${GENMODULE} ${ARGN})` — `upstream/drkonqi/cmake/FindPythonModule.cmake:13`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/drkonqi/CMakeLists.txt:16`
- `find_package(GDB 12)` — `upstream/drkonqi/CMakeLists.txt:88`
- `find_package(PkgConfig QUIET)` — `upstream/drkonqi/cmake/FindSystemd.cmake:13`
- `find_package(PolkitQt6-1)` — `upstream/drkonqi/CMakeLists.txt:103`
- `find_package(Python3 3.11 COMPONENTS Interpreter)` — `upstream/drkonqi/CMakeLists.txt:83`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Widgets DBus Concurrent Quick)` — `upstream/drkonqi/CMakeLists.txt:50`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Test)` — `upstream/drkonqi/CMakeLists.txt:53`
- `find_package(Systemd 255)` — `upstream/drkonqi/CMakeLists.txt:100`
- `find_package(coredumpctl)` — `upstream/drkonqi/CMakeLists.txt:106`
- `find_package(eu-unstrip)` — `upstream/drkonqi/CMakeLists.txt:92`
- `find_package(flatpak-coredumpctl)` — `upstream/drkonqi/CMakeLists.txt:115`
- `pkg_check_modules(Systemd QUIET IMPORTED_TARGET GLOBAL libsystemd)` — `upstream/drkonqi/cmake/FindSystemd.cmake:14`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/drkonqi/CMakeLists.txt:1`

- `if (!dump.exe.endsWith("/kwin_wayland"_L1) && !dump.exe.endsWith("/kwin_x11"_L1)) {` — `upstream/drkonqi/src/coredump/launcher/main.cpp:104`
- `object.insert(u"restarted"_s, true); // Cannot restart kwin. Autostarts if anything.` — `upstream/drkonqi/src/coredump/launcher/main.cpp:111`
- `return metadata; // isn't kwin` — `upstream/drkonqi/src/coredump/launcher/main.cpp:105`
- `set_package_properties(PolkitQt6-1 PROPERTIES TYPE REQUIRED PURPOSE "Reading kwin_wayland crashes")` — `upstream/drkonqi/CMakeLists.txt:104`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/drkonqi/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/drkonqi/src/systemd/org.freedesktop.DBus.Properties.xml:8`
- `org.freedesktop.Notifications` — `upstream/drkonqi/src/statusnotifier_activationclosetimer.h:32`
- `org.freedesktop.systemd1.Manager` — `upstream/drkonqi/src/systemd/org.freedesktop.systemd1.Manager.xml:8`
- `org.freedesktop.systemd1.Service` — `upstream/drkonqi/src/systemd/memoryfence.cpp:83`
- `org.freedesktop.systemd1.Unit` — `upstream/drkonqi/src/systemd/org.freedesktop.systemd1.Unit.xml:8`
- `org.kde.KSMServerInterface` — `upstream/drkonqi/src/main.cpp:87`
- `org.kde.StatusNotifierWatcher` — `upstream/drkonqi/src/statusnotifier_activationclosetimer.h:32`
- `org.kde.drkonqi` — `upstream/drkonqi/src/coredump/polkit/main.cpp:126`
- `org.kde.ksmserver` — `upstream/drkonqi/src/main.cpp:87`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed reports (mytop-reports) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:18`
