# kup

Pinned source v6.8.4 from annotated tag object `00cd7c02e782e84778f01c74d82ed45438e55591`, which resolves to commit `59d6f1e2b10372e06035a7d336ee8c1b24f8f210` in [the upstream repository](https://invent.kde.org/plasma/kup/-/tree/59d6f1e2b10372e06035a7d336ee8c1b24f8f210).

Imported by `cc0ec85e46eb927fc8300381bc5abd332172b46a` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `648f544c56f4d6e5c88cca31afd325b986a21cc3`. Manifest entry `MANIFEST.md:35`.

## SPDX evidence

Manifest license inventory: GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:35`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-only` — `upstream/kup/kcm/folderselectionmodel.h:8`
- `GPL-2.0-or-later` — `upstream/kup/CMakeLists.txt:3`
- `GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kup/kcm/kupkcm.h:3`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/kup/org.kde.kup.appdata.xml:48`
- `Plasma` — `upstream/kup/org.kde.kup.appdata.xml:48`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kup/CMakeLists.txt:17`
- `find_package(KF${QT_MAJOR_VERSION} ${KF6_MIN_VERSION} REQUIRED COMPONENTS Solid KIO IdleTime I18n Notifications CoreAddons DBusAddons Config JobWidgets WidgetsAddons XmlGui KCMUtils)` — `upstream/kup/CMakeLists.txt:38`
- `find_package(LibGit2 REQUIRED)` — `upstream/kup/CMakeLists.txt:21`
- `find_package(Plasma REQUIRED)` — `upstream/kup/CMakeLists.txt:54`
- `find_package(Qt${QT_MAJOR_VERSION} ${QT_MIN_VERSION} REQUIRED COMPONENTS Core Widgets)` — `upstream/kup/CMakeLists.txt:37`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kup/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kup/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.PowerManagement` — `upstream/kup/daemon/planexecutor.cpp:24`
- `org.kde.kupdaemon` — `upstream/kup/daemon/kupdaemon.h:10`
- `org.kde.kupdaemon.KupDaemon` — `upstream/kup/daemon/org.kde.kupdaemon.KupDaemon.xml:4`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:35`
