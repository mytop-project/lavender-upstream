# oxygen-sounds

Pinned source v6.8.4 from annotated tag object `c4c0efbea1901554e5362fe3b14de79f0352335a`, which resolves to commit `29577210994c598effa1ec2cd01b0ca41dbeaeae` in [the upstream repository](https://invent.kde.org/plasma/oxygen-sounds/-/tree/29577210994c598effa1ec2cd01b0ca41dbeaeae).

Imported by `2b822664b9fbfcdd913f338df8bd7fb2151585b1` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `5697873e3e06bbe06766d3e61e61f7a034508ca7`. Manifest entry `MANIFEST.md:48`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, CC-BY-3.0, CC0-1.0, LGPL-3.0-or-later. `MANIFEST.md:48`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/oxygen-sounds/CMakeLists.txt:2`
- `CC-BY-3.0` — `upstream/oxygen-sounds/sounds/oxygen/stereo/camera-shutter.wav.license:3`
- `LGPL-3.0-or-later` — `upstream/oxygen-sounds/sounds/oxygen/index.theme.license:3`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:48`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/oxygen-sounds/CMakeLists.txt:14`

## KWin dependency

No direct KWin requirement surfaced in the inspected declarations. Runtime and transitive independence remain unverified. `upstream/oxygen-sounds/CMakeLists.txt:1`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/oxygen-sounds/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/oxygen-sounds/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:48`
