# plasma-login-manager

Pinned source v6.8.4 from annotated tag object `5e830f146759e43d3c2782846bed8f4e73fce026`, which resolves to commit `48ce293aac112df24f4ecb3b4bafc087463ddb29` in [the upstream repository](https://invent.kde.org/plasma/plasma-login-manager/-/tree/48ce293aac112df24f4ecb3b4bafc087463ddb29).

Imported by `fe6d6a043d5ef1e64e94f4e5de4b6aea3bccd0c4` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `0b1c3c34be2398d745524c0ab9e5d2cfad08e831`. Manifest entry `MANIFEST.md:58`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-or-later, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:58`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-login-manager/autotests/CMakeLists.txt:2`
- `BSD-3-Clause` — `upstream/plasma-login-manager/src/frontend/kcm/Messages.sh:3`
- `CC0-1.0` — `upstream/plasma-login-manager/src/common/mainconfig.kcfgc:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-login-manager/src/frontend/wallpaper/main.cpp:4`
- `GPL-2.0-or-later` — `upstream/plasma-login-manager/src/daemon/Seat.h:4`
- `GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-login-manager/src/frontend/kcm/ui/main.qml:7`
- `LGPL-2.0-or-later` — `upstream/plasma-login-manager/src/frontend/greeter/main.cpp:4`
- `LGPL-2.1-or-later` — `upstream/plasma-login-manager/src/auth/Auth.h:5`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/plasma-login-manager/src/frontend/kcm/ui/main.qml:180`
- `Plasma` — `upstream/plasma-login-manager/src/frontend/kcm/ui/main.qml:28`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(DL_LIBRARY dl)` — `upstream/plasma-login-manager/cmake/FindPAM.cmake:15`
- `find_library(HAVE_PAM_FAILLOCK NAME pam_faillock.so PATH_SUFFIXES security)` — `upstream/plasma-login-manager/cmake/FindPAM.cmake:16`
- `find_library(PAM_LIBRARY pam)` — `upstream/plasma-login-manager/cmake/FindPAM.cmake:14`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-login-manager/CMakeLists.txt:20`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config Package WindowSystem I18n DBusAddons KCMUtils Auth KIO CoreAddons)` — `upstream/plasma-login-manager/CMakeLists.txt:41`
- `find_package(KF6Screen ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-login-manager/CMakeLists.txt:46`
- `find_package(LayerShellQt ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-login-manager/CMakeLists.txt:43`
- `find_package(LibKLookAndFeel ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-login-manager/CMakeLists.txt:45`
- `find_package(LibKWorkspace ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-login-manager/CMakeLists.txt:44`
- `find_package(PAM REQUIRED)` — `upstream/plasma-login-manager/CMakeLists.txt:49`
- `find_package(PkgConfig)` — `upstream/plasma-login-manager/CMakeLists.txt:52`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-login-manager/CMakeLists.txt:42`
- `find_package(Qt6 CONFIG REQUIRED Core DBus Gui Qml Quick LinguistTools Test QuickTest ShaderTools)` — `upstream/plasma-login-manager/CMakeLists.txt:40`
- `pkg_check_modules(LIBSYSTEMD REQUIRED "libsystemd" IMPORTED_TARGET)` — `upstream/plasma-login-manager/CMakeLists.txt:59`
- `pkg_check_modules(LIBXAU REQUIRED "xau" IMPORTED_TARGET)` — `upstream/plasma-login-manager/CMakeLists.txt:55`
- `pkg_check_modules(SYSTEMD REQUIRED "systemd")` — `upstream/plasma-login-manager/CMakeLists.txt:57`

## KWin dependency

Yes for the cited integration path. Its build, plugin or launch declaration names KWin directly.

- `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/kwin_wayland --no-lockscreen --no-global-shortcuts --no-kactivities --inputmethod plasma-keyboard --locale1` — `upstream/plasma-login-manager/src/frontend/startkde/plasma-login-kwin_wayland.service.in:7`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-login-manager/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/plasma-login-manager/src/daemon/DaemonApp.cpp:100`
- `org.freedesktop.DisplayManager` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.DisplayManager.xml:4`
- `org.freedesktop.DisplayManager.Seat` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.DisplayManager.Seat.xml:3`
- `org.freedesktop.DisplayManager.Session` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.DisplayManager.Session.xml:3`
- `org.freedesktop.DisplayManager.conf` — `upstream/plasma-login-manager/CMakeLists.txt:91`
- `org.freedesktop.login1` — `upstream/plasma-login-manager/src/daemon/LogindDBusTypes.h:30`
- `org.freedesktop.login1.Manager` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.login1.Manager.xml:4`
- `org.freedesktop.login1.Seat` — `upstream/plasma-login-manager/src/daemon/LogindDBusTypes.h:38`
- `org.freedesktop.login1.Session` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.login1.Session.xml:4`
- `org.freedesktop.login1.User` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.login1.User.xml:4`
- `org.freedesktop.systemd1` — `upstream/plasma-login-manager/src/daemon/DaemonApp.cpp:98`
- `org.freedesktop.systemd1.Privileged` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.login1.Seat.xml:29`
- `org.kde.plasma.wallpaper` — `upstream/plasma-login-manager/src/frontend/wallpaper/wallpaperapp.cpp:50`
- `org.qtproject.QtDBus.MethodName` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.login1.Session.xml:83`
- `org.qtproject.QtDBus.PropertyGetter` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.login1.Session.xml:63`
- `org.qtproject.QtDBus.QtTypeName` — `upstream/plasma-login-manager/data/interfaces/org.freedesktop.login1.Seat.xml:9`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:58`
