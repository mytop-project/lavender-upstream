# milou

Pinned source v6.8.4 from annotated tag object `f0ce9b79fb9f1c3c460c910aaf027a26e0901032`, which resolves to commit `409f03d2851f71e7daa70ff647a9829e89f92fab` in [the upstream repository](https://invent.kde.org/plasma/milou/-/tree/409f03d2851f71e7daa70ff647a9829e89f92fab).

Imported by `a84720013dfb4f6b6f9f258ffbb35ff6e53a4f26` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `8d78652e991dc6bec6032dc0ae497c569daa288f`. Manifest entry `MANIFEST.md:45`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:45`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/milou/lib/mousehelper.h:4`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/milou/plasmoid/main.qml:5`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:45`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/milou/CMakeLists.txt:14`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS I18n Runner Svg Config)` — `upstream/milou/CMakeLists.txt:29`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/milou/CMakeLists.txt:30`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED NO_MODULE COMPONENTS Qml Quick Widgets)` — `upstream/milou/CMakeLists.txt:28`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/milou/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/milou/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/milou/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:45`
