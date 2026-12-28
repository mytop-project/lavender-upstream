# kdecoration

Pinned source v6.8.4 from annotated tag object `cd6d41e73958ae99e3634d0d3c30d1654d9fd16a`, which resolves to commit `0f8517ca9e86a4cfadb712ef1b0ce59d82b26c50` in [the upstream repository](https://invent.kde.org/plasma/kdecoration/-/tree/0f8517ca9e86a4cfadb712ef1b0ce59d82b26c50).

Imported by `3b907c0a6fd9ae7a5956bdee1074d34c60d8d2df` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `47c700c723c4592800dcaab2a921950143f9fc0f`. Manifest entry `MANIFEST.md:23`.

## SPDX evidence

Manifest license inventory: CC0-1.0, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:23`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kdecoration/src/decoration.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:23`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kdecoration/CMakeLists.txt:14`
- `find_package(KF6I18n ${KF6_MIN_VERSION} CONFIG REQUIRED)` — `upstream/kdecoration/CMakeLists.txt:53`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core Gui Test )` — `upstream/kdecoration/CMakeLists.txt:37`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/kdecoration/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kdecoration/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/kdecoration/CMakeLists.txt:1`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed compositor role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:23`
