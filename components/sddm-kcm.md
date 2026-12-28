# sddm-kcm

Pinned source v6.8.4 from annotated tag object `4c930bb1d7baa0417f6fdf1e2e892fe123b56f06`, which resolves to commit `85ed5e4ca4b75d4d5382a320d5a4386a6171a706` in [the upstream repository](https://invent.kde.org/plasma/sddm-kcm/-/tree/85ed5e4ca4b75d4d5382a320d5a4386a6171a706).

Imported by `a6125a63b86936d06a2e0a67d64c2c1f29f82110` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `249987e68ef81e29e96c51a95b0a0ab281866a66`. Manifest entry `MANIFEST.md:77`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:77`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `CC0-1.0` — `upstream/sddm-kcm/src/sddmsettings.kcfg:4`
- `GPL-2.0-or-later` — `upstream/sddm-kcm/sddmauthhelper.h:5`
- `GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/sddm-kcm/src/sddmdata.h:3`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/sddm-kcm/src/ui/Advanced.qml:131`
- `Plasma` — `upstream/sddm-kcm/src/ui/main.qml:29`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/sddm-kcm/CMakeLists.txt:11`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS CoreAddons I18n Auth KIO Archive NewStuff KCMUtils Service )` — `upstream/sddm-kcm/CMakeLists.txt:24`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Gui Widgets Qml Quick QuickWidgets DBus)` — `upstream/sddm-kcm/CMakeLists.txt:22`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/sddm-kcm/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/sddm-kcm/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.systemd1` — `upstream/sddm-kcm/src/sddmdata.cpp:20`

## Disposition

`fork-later` — Review adaptation of the proposed shell (plasma-workspace fork) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:77`
