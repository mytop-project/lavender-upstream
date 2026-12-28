# aurorae

Pinned source v6.8.4 from annotated tag object `9b6356f648080ec78e038a3c5eec61101865b447`, which resolves to commit `1931b5027058bd3c7b175bc51487ae4371784b77` in [the upstream repository](https://invent.kde.org/plasma/aurorae/-/tree/1931b5027058bd3c7b175bc51487ae4371784b77).

Imported by `2464d3ba833c78851b1ff891108b6e01cc964218` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `7be4d44aef0eea6dd23730813d220e7ad9bce859`. Manifest entry `MANIFEST.md:11`.

## SPDX evidence

Manifest license inventory: CC0-1.0, GPL-2.0-or-later, MIT. `MANIFEST.md:11`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-3-Clause` — `upstream/aurorae/v2/CMakeLists.txt:2`
- `GPL-2.0-or-later` — `upstream/aurorae/auroraeshared.h:4`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:11`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/aurorae/CMakeLists.txt:15`
- `find_package(KDecoration3 ${PROJECT_DEP_VERSION} CONFIG REQUIRED)` — `upstream/aurorae/CMakeLists.txt:53`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS ColorScheme Config CoreAddons I18n KCMUtils NewStuff Package Svg )` — `upstream/aurorae/CMakeLists.txt:42`
- `find_package(KF6Svg ${KF6_MIN_VERSION} CONFIG)` — `upstream/aurorae/CMakeLists.txt:55`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core DBus Quick UiTools Widgets )` — `upstream/aurorae/CMakeLists.txt:34`

## KWin dependency

Yes for the cited integration path. Its build, plugin or launch declaration names KWin directly.

- `LIBRARY_OUTPUT_NAME "org.kde.kwin.aurorae"` — `upstream/aurorae/v1/CMakeLists.txt:9`
- `LIBRARY_OUTPUT_NAME "org.kde.kwin.aurorae.v2"` — `upstream/aurorae/v2/CMakeLists.txt:6`
- `Q_ASSERT(QLatin1String(uri) == QLatin1String("org.kde.kwin.decorations.plastik"));` — `upstream/aurorae/v1/themes/plastik/code/plastikplugin.cpp:18`
- `Q_PLUGIN_METADATA(IID "org.kde.kwin.decorations.plastik")` — `upstream/aurorae/v1/themes/plastik/code/plastikplugin.h:12`
- `engine->addImageProvider(QLatin1String("plastik"), new KWin::PlastikButtonProvider());` — `upstream/aurorae/v1/themes/plastik/code/plastikplugin.cpp:19`
- `import org.kde.kwin.decoration` — `upstream/aurorae/v1/qml/aurorae.qml:7`
- `import org.kde.kwin.decorations.plastik` — `upstream/aurorae/v1/themes/plastik/package/contents/ui/main.qml:8`
- `m_engine->importPlugin(pluginPath, "org.kde.kwin.decoration", nullptr);` — `upstream/aurorae/v1/aurorae.cpp:209`
- `qmlRegisterAnonymousType<KDecoration3::DecoratedWindow>("org.kde.kwin.decoration", 0);` — `upstream/aurorae/v1/aurorae.cpp:213`
- `qmlRegisterAnonymousType<KDecoration3::Decoration>("org.kde.kwin.decoration", 0);` — `upstream/aurorae/v1/aurorae.cpp:212`
- `qmlRegisterType<Borders>("org.kde.kwin.decoration", 0, 1, "Borders");` — `upstream/aurorae/v1/aurorae.cpp:210`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/aurorae/CMakeLists.txt:1`

## D-Bus interfaces

No literal D-Bus name surfaced in the scanned source. Generated and dynamic names remain unverified. `upstream/aurorae/CMakeLists.txt:1`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:11`
