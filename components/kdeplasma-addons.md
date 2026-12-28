# kdeplasma-addons

Pinned source v6.8.4 from annotated tag object `e8f3e4eb425f2bd8d3c750ff71e0167f8caa486c`, which resolves to commit `2182321b413bd504ee232fabca34d652c0227ed9` in [the upstream repository](https://invent.kde.org/plasma/kdeplasma-addons/-/tree/2182321b413bd504ee232fabca34d652c0227ed9).

Imported by `664ecd56125b7abd5b075e69e7c1e39f34b8519c` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `e1ec7228eeae123e4204e3b5267ec2726f232056`. Manifest entry `MANIFEST.md:24`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, GPL-3.0-or-later, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-2.1-or-later, LGPL-3.0-only, LGPL-3.0-or-later, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL, MIT. `MANIFEST.md:24`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/kdeplasma-addons/applets/binary-clock/CMakeLists.txt:2`
- `BSD-3-Clause` — `upstream/kdeplasma-addons/kwin/CMakeLists.txt:4`
- `CC0-1.0` — `upstream/kdeplasma-addons/applets/weather/PlasmaWeather.cmake.in:2`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kdeplasma-addons/applets/colorpicker/utils.h:4`
- `GPL-2.0-or-later` — `upstream/kdeplasma-addons/profiles/profilesmodel.h:3`
- `GPL-3.0-or-later` — `upstream/kdeplasma-addons/applets/timer/main.qml:4`
- `LGPL-2.0-only` — `upstream/kdeplasma-addons/dict/dictengine.h:6`
- `LGPL-2.0-or-later` — `upstream/kdeplasma-addons/applets/weather/types.h:2`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kdeplasma-addons/kdeds/CMakeLists.txt:2`
- `LGPL-2.1-or-later` — `upstream/kdeplasma-addons/applets/notes/note.h:4`
- `LGPL-3.0-or-later` — `upstream/kdeplasma-addons/plasmacalendarplugins/alternatecalendar/provider/solarutils.h:4`
- `LicenseRef-KDE-Accepted-GPL` — `upstream/kdeplasma-addons/wallpapers/potd/plugins/providers/simonstalenhagprovider.h:4`
- `MIT` — `upstream/kdeplasma-addons/appiumtests/calculatortest.py:3`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KWin` — `upstream/kdeplasma-addons/kwin/effects/cube/kcm/cubeeffectkcm.cpp:36`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(Corrosion REQUIRED)` — `upstream/kdeplasma-addons/CMakeLists.txt:114`
- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kdeplasma-addons/CMakeLists.txt:21`
- `find_package(ICU 66.1 COMPONENTS uc i18n)` — `upstream/kdeplasma-addons/CMakeLists.txt:97`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config CoreAddons DBusAddons Declarative GlobalAccel GuiAddons Holidays I18n Auth KIO KCMUtils Notifications)` — `upstream/kdeplasma-addons/CMakeLists.txt:49`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS KIO )` — `upstream/kdeplasma-addons/templates/plasmapotdprovider/CMakeLists.txt:19`
- `find_package(KF6ItemModels CONFIG)` — `upstream/kdeplasma-addons/CMakeLists.txt:90`
- `find_package(KF6KirigamiAddons CONFIG)` — `upstream/kdeplasma-addons/CMakeLists.txt:83`
- `find_package(KF6Purpose CONFIG QUIET)` — `upstream/kdeplasma-addons/CMakeLists.txt:75`
- `find_package(Plasma ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/kdeplasma-addons/CMakeLists.txt:72`
- `find_package(PlasmaPotdProvider CONFIG)` — `upstream/kdeplasma-addons/templates/plasmapotdprovider/CMakeLists.txt:24`
- `find_package(PlasmaQuick ${PROJECT_DEP_VERSION} REQUIRED)` — `upstream/kdeplasma-addons/CMakeLists.txt:73`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Core )` — `upstream/kdeplasma-addons/templates/plasmapotdprovider/CMakeLists.txt:14`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED Core Gui DBus Network Quick Qml Widgets Test )` — `upstream/kdeplasma-addons/CMakeLists.txt:38`
- `find_package(Qt6Quick3D CONFIG)` — `upstream/kdeplasma-addons/CMakeLists.txt:107`
- `find_package(Qt6WebEngineQuick ${QT_MIN_VERSION} CONFIG)` — `upstream/kdeplasma-addons/applets/dict/CMakeLists.txt:1`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QDBusMessage msg = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/kdeplasma-addons/applets/colorpicker/grabwidget.cpp:65`
- `QDBusMessage reconfigureMessage = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin"),` — `upstream/kdeplasma-addons/kwin/effects/cube/kcm/cubeeffectkcm.cpp:77`
- `QStringLiteral("org.kde.kwin.ColorPicker"),` — `upstream/kdeplasma-addons/applets/colorpicker/grabwidget.cpp:67`
- `QStringLiteral("org.kde.kwin.Effects"),` — `upstream/kdeplasma-addons/kwin/effects/cube/kcm/cubeeffectkcm.cpp:79`
- `import org.kde.kwin as KWin` — `upstream/kdeplasma-addons/kwin/windowswitchers/compact/contents/ui/main.qml:15`
- `import org.kde.kwin as KWinComponents` — `upstream/kdeplasma-addons/kwin/effects/cube/package/contents/ui/Cube.qml:9`
- `import org.kde.kwin.private.effects` — `upstream/kdeplasma-addons/kwin/windowswitchers/flipswitch/contents/ui/main.qml:17`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kdeplasma-addons/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.login1` — `upstream/kdeplasma-addons/wallpapers/potd/plugins/potdengine.cpp:231`
- `org.kde.KWin` — `upstream/kdeplasma-addons/applets/colorpicker/grabwidget.cpp:65`
- `org.kde.kameleon.qmk.helper` — `upstream/kdeplasma-addons/kdeds/kameleon/qmk/qmk.cpp:18`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed shell (plasma-workspace fork) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:24`
