# flatpak-kcm

Pinned source v6.8.4 from annotated tag object `20c5057c73e2aca0e6b5213552cbd2314ebdc58b`, which resolves to commit `3c28fa9d10f2e653a30cc20c38d618811d6d0c32` in [the upstream repository](https://invent.kde.org/plasma/flatpak-kcm/-/tree/3c28fa9d10f2e653a30cc20c38d618811d6d0c32).

Imported by `b0c9d552605bbdf23836d1f92847aaa21df49412` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `f8ce817b429bbb046b18414d1ce12044f68dc11c`. Manifest entry `MANIFEST.md:19`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC-BY-SA-4.0, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.1-or-later, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:19`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/flatpak-kcm/CMakeLists.txt:4`
- `BSD-3-Clause` — `upstream/flatpak-kcm/Messages.sh:3`
- `CC0-1.0` — `upstream/flatpak-kcm/org.freedesktop.impl.portal.PermissionStore.xml:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/flatpak-kcm/appsmodel.h:2`
- `GPL-2.0-or-later` — `upstream/flatpak-kcm/kcm.h:5`
- `LGPL-2.1-or-later` — `upstream/flatpak-kcm/flatpakcommon.h:3`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:19`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/flatpak-kcm/CMakeLists.txt:18`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons I18n KCMUtils ItemModels Service )` — `upstream/flatpak-kcm/CMakeLists.txt:37`
- `find_package(PkgConfig REQUIRED)` — `upstream/flatpak-kcm/CMakeLists.txt:21`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Quick Svg )` — `upstream/flatpak-kcm/CMakeLists.txt:32`
- `pkg_check_modules(Flatpak REQUIRED IMPORTED_TARGET flatpak>=0.11.8)` — `upstream/flatpak-kcm/CMakeLists.txt:22`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/flatpak-kcm/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/flatpak-kcm/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `com.feralinteractive.GameMode` — `upstream/flatpak-kcm/kcm.cpp:132`
- `org.freedesktop.impl.portal.PermissionStore` — `upstream/flatpak-kcm/org.freedesktop.impl.portal.PermissionStore.xml:8`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed updates (mytop-updates) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:19`
