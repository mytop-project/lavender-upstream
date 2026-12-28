# plasma-browser-integration

Pinned source v6.8.4 from annotated tag object `495dd77c0331c1437c3cd0af571afb48313ec19c`, which resolves to commit `8ee3e425975daffa0075dd1e8f45dc3d3e3e9ef6` in [the upstream repository](https://invent.kde.org/plasma/plasma-browser-integration/-/tree/8ee3e425975daffa0075dd1e8f45dc3d3e3e9ef6).

Imported by `e9e0baf38ecd81ac715c595ff61f50b26eff176a` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `2d8a31fce833b218ca9a1b907c849e1a8a418fd1`. Manifest entry `MANIFEST.md:52`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later, GPL-3.0-or-later, MIT. `MANIFEST.md:52`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-browser-integration/flatpak-integrator/CMakeLists.txt:1`
- `CC0-1.0` — `upstream/plasma-browser-integration/flatpak-integrator/browserintegrationflatpakintegrator.json.license:1`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-browser-integration/flatpak-integrator/plugin.cpp:1`
- `GPL-2.0-or-later` — `upstream/plasma-browser-integration/reminder/browserintegrationreminder.h:6`
- `GPL-3.0-or-later` — `upstream/plasma-browser-integration/host/pluginmanager.h:4`
- `MIT` — `upstream/plasma-browser-integration/host/main.cpp:5`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Plasma` — `upstream/plasma-browser-integration/reminder/browserintegrationreminder.cpp:142`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-browser-integration/CMakeLists.txt:14`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS KIO I18n CoreAddons Config Crash DBusAddons Notifications Runner Purpose FileMetaData JobWidgets Service)` — `upstream/plasma-browser-integration/CMakeLists.txt:33`
- `find_package(LibTaskManager ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-browser-integration/CMakeLists.txt:50`
- `find_package(PlasmaActivities ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/plasma-browser-integration/CMakeLists.txt:49`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Gui DBus Widgets )` — `upstream/plasma-browser-integration/CMakeLists.txt:27`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-browser-integration/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-browser-integration/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/plasma-browser-integration/host/mprisplugin.cpp:115`
- `org.kde.ActivityManager` — `upstream/plasma-browser-integration/reminder/browserintegrationreminder.cpp:70`
- `org.kde.kdeconnect` — `upstream/plasma-browser-integration/host/kdeconnectplugin.cpp:15`
- `org.kde.kded6` — `upstream/plasma-browser-integration/reminder/browserintegrationreminder.cpp:184`
- `org.kde.krunner1` — `upstream/plasma-browser-integration/dbus/org.kde.krunner1.xml:3`
- `org.kde.plasma.browser.integration` — `upstream/plasma-browser-integration/flatpak-integrator/plugin.cpp:162`
- `org.kde.plasma.browser_integration` — `upstream/plasma-browser-integration/host/main.cpp:110`
- `org.mpris.MediaPlayer2` — `upstream/plasma-browser-integration/dbus/org.mpris.MediaPlayer2.xml:3`
- `org.mpris.MediaPlayer2.Player` — `upstream/plasma-browser-integration/dbus/org.mpris.MediaPlayer2.Player.xml:3`
- `org.mpris.MediaPlayer2.plasma-browser-integration` — `upstream/plasma-browser-integration/host/mprisplugin.cpp:24`
- `org.qtproject.QtDBus.QtTypeName` — `upstream/plasma-browser-integration/dbus/org.mpris.MediaPlayer2.Player.xml:59`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:52`
