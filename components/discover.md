# discover

Pinned source v6.8.4 from annotated tag object `5de04d397e554b48cb72e86c5dfb6a70b2313837`, which resolves to commit `7924c7e5d0f5a8cbf6f0b1cae0182fa1df7d101d` in [the upstream repository](https://invent.kde.org/plasma/discover/-/tree/7924c7e5d0f5a8cbf6f0b1cae0182fa1df7d101d).

Imported by `e95d6857cf2eaeedee450e550819ef724fb12f8b` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `5202eadcf2bc47770c51e7a91c561b420823ed5b`. Manifest entry `MANIFEST.md:17`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:17`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/discover/kcm/CMakeLists.txt:2`
- `CC0-1.0` — `upstream/discover/libdiscover/backends/SystemdSysupdateBackend/org.freedesktop.sysupdate1.xml:3`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/discover/kcm/updates.h:4`
- `GPL-2.0-or-later` — `upstream/discover/libdiscover/backends/PackageKitBackend/pk-offline-private.h:5`
- `LGPL-2.0-or-later` — `upstream/discover/DiscoverConfig.h.in:1`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/discover/discover/UnityLauncher.h:4`
- `LGPL-2.1-or-later` — `upstream/discover/notifier/org.freedesktop.login1.Manager.xml:1`
- `LGPL-3.0-or-later` — `upstream/discover/discover/PowerManagementInterface.h:4`
- `MIT` — `upstream/discover/libdiscover/backends/HoloBackend/com.steampowered.Atomupd1.xml:8`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/discover/discover/qml/Feedback.qml:15`
- `Plasma` — `upstream/discover/discover/main.cpp:124`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_library(PACKAGEKITQT2_LIBRARY NAMES packagekit-qt2 HINTS ${QPACKAGEKIT2_LIBRARIES} )` — `upstream/discover/cmake/FindPackageKitQt2.cmake:21`
- `find_package(ApkQt CONFIG)` — `upstream/discover/libdiscover/backends/CMakeLists.txt:94`
- `find_package(AppStreamQt 1.0.4 CONFIG REQUIRED)` — `upstream/discover/CMakeLists.txt:40`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/discover/CMakeLists.txt:13`
- `find_package(KF6 ${KF6_MIN_VERSION} OPTIONAL_COMPONENTS UserFeedback)` — `upstream/discover/CMakeLists.txt:37`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED Kirigami CoreAddons Config Crash DBusAddons I18n Archive XmlGui KIO KCMUtils IdleTime Notifications Purpose StatusNotifierItem IconThemes)` — `upstream/discover/CMakeLists.txt:36`
- `find_package(KF6 REQUIRED Notifications)` — `upstream/discover/libdiscover/backends/PackageKitBackend/CMakeLists.txt:1`
- `find_package(KF6Attica ${KF6_MIN_VERSION} CONFIG)` — `upstream/discover/CMakeLists.txt:41`
- `find_package(KF6Auth ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/discover/libdiscover/backends/SnapBackend/CMakeLists.txt:1`
- `find_package(KF6Auth CONFIG REQUIRED)` — `upstream/discover/libdiscover/backends/AlpineApkBackend/CMakeLists.txt:1`
- `find_package(KF6JobWidgets CONFIG REQUIRED)` — `upstream/discover/libdiscover/backends/AlpineApkBackend/CMakeLists.txt:2`
- `find_package(KF6KirigamiAddons 1.10.0 REQUIRED)` — `upstream/discover/CMakeLists.txt:44`
- `find_package(KF6NewStuff ${KF6_MIN_VERSION} CONFIG)` — `upstream/discover/CMakeLists.txt:42`
- `find_package(PkgConfig REQUIRED)` — `upstream/discover/CMakeLists.txt:34`
- `find_package(PkgConfig)` — `upstream/discover/cmake/FindPackageKitQt2.cmake:15`
- `find_package(QCoro6 REQUIRED COMPONENTS Core DBus Network)` — `upstream/discover/CMakeLists.txt:59`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG OPTIONAL_COMPONENTS WebView)` — `upstream/discover/CMakeLists.txt:32`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED CONFIG COMPONENTS Widgets Test Network Concurrent DBus Quick QuickControls2)` — `upstream/discover/CMakeLists.txt:31`
- `find_package(Snapd 1.65)` — `upstream/discover/libdiscover/backends/CMakeLists.txt:60`
- `find_package(packagekitqt6 1.0.1 CONFIG)` — `upstream/discover/CMakeLists.txt:39`
- `pkg_check_modules(Flatpak IMPORTED_TARGET flatpak>=0.11.8)` — `upstream/discover/CMakeLists.txt:50`
- `pkg_check_modules(Fwupd IMPORTED_TARGET fwupd>=2.1.1)` — `upstream/discover/CMakeLists.txt:51`
- `pkg_check_modules(Markdown IMPORTED_TARGET libmarkdown)` — `upstream/discover/CMakeLists.txt:52`
- `pkg_check_modules(Ostree IMPORTED_TARGET ostree-1)` — `upstream/discover/CMakeLists.txt:56`
- `pkg_check_modules(QPACKAGEKIT2 packagekit-qt2>=0.8)` — `upstream/discover/cmake/FindPackageKitQt2.cmake:16`
- `pkg_check_modules(RpmOstree IMPORTED_TARGET rpm-ostree-1)` — `upstream/discover/CMakeLists.txt:57`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/discover/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/discover/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `com.steampowered.Atomupd1` — `upstream/discover/libdiscover/backends/HoloBackend/com.steampowered.Atomupd1.xml:35`
- `org.freedesktop.DBus.Introspectable` — `upstream/discover/libdiscover/backends/SystemdSysupdateBackend/org.freedesktop.sysupdate1.xml:21`
- `org.freedesktop.DBus.Peer` — `upstream/discover/libdiscover/backends/SystemdSysupdateBackend/org.freedesktop.sysupdate1.xml:15`
- `org.freedesktop.DBus.Properties` — `upstream/discover/libdiscover/backends/HoloBackend/org.freedesktop.DBus.Properties.xml:4`
- `org.freedesktop.PowerManagement.Inhibit` — `upstream/discover/discover/PowerManagementInterface.cpp:121`
- `org.freedesktop.login1` — `upstream/discover/discover/DiscoverObject.cpp:741`
- `org.freedesktop.login1.Manager` — `upstream/discover/notifier/org.freedesktop.login1.Manager.xml:5`
- `org.freedesktop.systemd1.Privileged` — `upstream/discover/notifier/org.freedesktop.login1.Manager.xml:77`
- `org.freedesktop.sysupdate1.Job` — `upstream/discover/libdiscover/backends/SystemdSysupdateBackend/org.freedesktop.sysupdate1.xml:69`
- `org.freedesktop.sysupdate1.Manager` — `upstream/discover/libdiscover/backends/SystemdSysupdateBackend/org.freedesktop.sysupdate1.xml:51`
- `org.freedesktop.sysupdate1.Target` — `upstream/discover/libdiscover/backends/SystemdSysupdateBackend/org.freedesktop.sysupdate1.xml:85`
- `org.gtk.GDBus.C.UnixFD` — `upstream/discover/libdiscover/backends/RpmOstreeBackend/org.projectatomic.rpmostree1.xml:147`
- `org.kde.LogoutPrompt` — `upstream/discover/discover/DiscoverObject.cpp:720`
- `org.kde.Shutdown` — `upstream/discover/discover/DiscoverObject.cpp:736`
- `org.kde.discover` — `upstream/discover/notifier/DiscoverNotifier.cpp:183`
- `org.projectatomic.rpmostree1` — `upstream/discover/libdiscover/backends/RpmOstreeBackend/RpmOstreeBackend.cpp:25`
- `org.projectatomic.rpmostree1.OS` — `upstream/discover/libdiscover/backends/RpmOstreeBackend/org.projectatomic.rpmostree1.xml:77`
- `org.projectatomic.rpmostree1.OSExperimental` — `upstream/discover/libdiscover/backends/RpmOstreeBackend/org.projectatomic.rpmostree1.xml:488`
- `org.projectatomic.rpmostree1.Sysroot` — `upstream/discover/libdiscover/backends/RpmOstreeBackend/org.projectatomic.rpmostree1.xml:19`
- `org.projectatomic.rpmostree1.Transaction` — `upstream/discover/libdiscover/backends/RpmOstreeBackend/org.projectatomic.rpmostree1.xml:511`
- `org.qtproject.QtDBus.PropertyGetter` — `upstream/discover/libdiscover/backends/SystemdSysupdateBackend/org.freedesktop.sysupdate1.xml:88`
- `org.qtproject.QtDBus.QtTypeName` — `upstream/discover/libdiscover/backends/HoloBackend/com.steampowered.Atomupd1.xml:142`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed updates (mytop-updates) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:17`
