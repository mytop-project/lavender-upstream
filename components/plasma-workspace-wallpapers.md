# plasma-workspace-wallpapers

Pinned source v6.8.4 from annotated tag object `4116b98b355dc051ca1f34aaaf03dc150a357738`, which resolves to commit `35eaed4e512907a01ecfb94709d5505b3c0436f3` in [the upstream repository](https://invent.kde.org/plasma/plasma-workspace-wallpapers/-/tree/35eaed4e512907a01ecfb94709d5505b3c0436f3).

Imported by `34bbe445a317429688621ca3d8bcadcdd7dc708c` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `f7fea60784badfef1f16ae766b90f26a2be14009`. Manifest entry `MANIFEST.md:70`.

## SPDX evidence

Manifest license inventory: see tree. `MANIFEST.md:70`

- `CC-BY-SA-4.0` is declared in individual metadata, for example `upstream/plasma-workspace-wallpapers/Altai/metadata.json:58`.
- Other wallpaper metadata says `LGPLv3`, for example `upstream/plasma-workspace-wallpapers/Autumn/metadata.json:57`. The LGPL version 3 text is bundled at `upstream/plasma-workspace-wallpapers/COPYING.LGPL3:2`. The metadata alone leaves the SPDX only/or-later distinction unresolved.
- A GPL version 2 text is bundled at `upstream/plasma-workspace-wallpapers/COPYING:8`. Confirm its applicability and the selected asset licenses before redistribution.

## User-facing marks

Flying Konqui appears as a visible wallpaper name in `upstream/plasma-workspace-wallpapers/FlyingKonqui/metadata.json:58`. Review the image and other installed wallpaper surfaces if selected.

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/plasma-workspace-wallpapers/CMakeLists.txt:12`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/plasma-workspace-wallpapers/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/plasma-workspace-wallpapers/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/plasma-workspace-wallpapers/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:70`
