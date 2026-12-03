# oxygen-sounds

Pinned source v6.8.4 `c4c0efbea190` · manifest entry `MANIFEST.md:48`. Evidence refers to this import.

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

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is an audit recommendation for the owning lane. `MANIFEST.md:48`
