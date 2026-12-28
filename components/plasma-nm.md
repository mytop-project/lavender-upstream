# plasma-nm

Pinned source v6.8.4 from annotated tag object `e8626c5293c099af84891325bb65c4e800c55078`, which resolves to commit `1898668a14b169919e906bea42b7797896402927` in [the upstream repository](https://invent.kde.org/plasma/plasma-nm/-/tree/1898668a14b169919e906bea42b7797896402927).

Imported by `1b38a93e4a56b98428a2bff04d6c1b7df846e7c4` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `c2b151aeb4747c9e58049681e12b9721af88e138`. Manifest entry `MANIFEST.md:61`.

## SPDX evidence

Manifest license inventory: BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:61`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/plasma-nm/kcms/CMakeLists.txt:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/plasma-nm/kded/service.h:8`
- `GPL-2.0-or-later` — `upstream/plasma-nm/vpn/ssh/nm-ssh-service.h:6`
- `LGPL-2.0-or-later` — `upstream/plasma-nm/libs/wirelessstatus.h:2`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/plasma-nm/libs/enums.h:4`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `Plasma` — `upstream/plasma-nm/libs/handler.cpp:140`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-nm/CMakeLists.txt:17`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED ColorScheme Completion CoreAddons DBusAddons KIO I18n JobWidgets NetworkManagerQt Notifications Service Solid WidgetsAddons)` — `upstream/plasma-nm/CMakeLists.txt:59`
- `find_package(KF6Kirigami ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-nm/CMakeLists.txt:82`
- `find_package(KF6Prison ${KF6_MIN_VERSION})` — `upstream/plasma-nm/CMakeLists.txt:89`
- `find_package(KF6QuickCharts ${KF6_MIN_VERSION} CONFIG)` — `upstream/plasma-nm/CMakeLists.txt:96`
- `find_package(OpenSSL REQUIRED)` — `upstream/plasma-nm/CMakeLists.txt:100`
- `find_package(PkgConfig REQUIRED)` — `upstream/plasma-nm/CMakeLists.txt:46`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/plasma-nm/CMakeLists.txt:77`
- `find_package(QCoro6 REQUIRED COMPONENTS Core DBus)` — `upstream/plasma-nm/CMakeLists.txt:106`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Gui Network Quick QuickWidgets Widgets )` — `upstream/plasma-nm/CMakeLists.txt:35`
- `find_package(Qt6Keychain 0.16.0 CONFIG REQUIRED)` — `upstream/plasma-nm/CMakeLists.txt:44`
- `find_package(Qt6WebEngineWidgets ${QT_MIN_VERSION} CONFIG REQUIRED)` — `upstream/plasma-nm/CMakeLists.txt:56`
- `pkg_check_modules(MOBILEBROADBANDPROVIDERINFO mobile-broadband-provider-info)` — `upstream/plasma-nm/CMakeLists.txt:103`
- `pkg_check_modules(NETWORKMANAGER IMPORTED_TARGET libnm>1.4.0 REQUIRED)` — `upstream/plasma-nm/CMakeLists.txt:102`
- `pkg_check_modules(OPENCONNECT IMPORTED_TARGET openconnect>=3.99)` — `upstream/plasma-nm/CMakeLists.txt:49`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-nm/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-nm/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.fedoraproject.FirewallD1` — `upstream/plasma-nm/libs/editor/settings/connectionwidget.cpp:184`
- `org.freedesktop.DBus.ObjectManager` — `upstream/plasma-nm/libs/handler.cpp:556`
- `org.freedesktop.DBus.Properties` — `upstream/plasma-nm/libs/handler.cpp:543`
- `org.freedesktop.NetworkManager.fortisslvpn` — `upstream/plasma-nm/vpn/fortisslvpn/nm-fortisslvpn-service.h:14`
- `org.freedesktop.NetworkManager.iodine` — `upstream/plasma-nm/vpn/iodine/nm-iodine-service.h:12`
- `org.freedesktop.NetworkManager.l2tp` — `upstream/plasma-nm/vpn/l2tp/nm-l2tp-service.h:11`
- `org.freedesktop.NetworkManager.l2tp.ppp` — `upstream/plasma-nm/vpn/l2tp/nm-l2tp-service.h:18`
- `org.freedesktop.NetworkManager.libreswan` — `upstream/plasma-nm/vpn/libreswan/nm-libreswan-service.h:12`
- `org.freedesktop.NetworkManager.openconnect` — `upstream/plasma-nm/vpn/openconnect/nm-openconnect-service.h:16`
- `org.freedesktop.NetworkManager.openvpn` — `upstream/plasma-nm/vpn/openvpn/nm-openvpn-service.h:15`
- `org.freedesktop.NetworkManager.pptp` — `upstream/plasma-nm/vpn/pptp/nm-pptp-service.h:19`
- `org.freedesktop.NetworkManager.pptp-ppp` — `upstream/plasma-nm/vpn/pptp/nm-pptp-service.h:14`
- `org.freedesktop.NetworkManager.pptp.ppp` — `upstream/plasma-nm/vpn/pptp/nm-pptp-service.h:16`
- `org.freedesktop.NetworkManager.ssh` — `upstream/plasma-nm/vpn/ssh/nm-ssh-service.h:12`
- `org.freedesktop.NetworkManager.sstp` — `upstream/plasma-nm/vpn/sstp/nm-sstp-service.h:18`
- `org.freedesktop.NetworkManager.sstp-ppp` — `upstream/plasma-nm/vpn/sstp/nm-sstp-service.h:13`
- `org.freedesktop.NetworkManager.sstp.ppp` — `upstream/plasma-nm/vpn/sstp/nm-sstp-service.h:15`
- `org.freedesktop.NetworkManager.strongswan` — `upstream/plasma-nm/vpn/strongswan/nm-strongswan-service.h:13`
- `org.freedesktop.NetworkManager.vpnc` — `upstream/plasma-nm/vpn/vpnc/nm-vpnc-service.h:12`
- `org.freedesktop.login1` — `upstream/plasma-nm/kded/notification.cpp:50`
- `org.kde.plasmanetworkmanagement` — `upstream/plasma-nm/kded/monitor.cpp:17`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:61`
