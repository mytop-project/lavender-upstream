# kde-cli-tools

Pinned source v6.8.4 from annotated tag object `d530fd20723a538ee51ab40f94e164433ffaaf85`, which resolves to commit `edad9b66fd10a1a751bf56850c982e6ac805fbaf` in [the upstream repository](https://invent.kde.org/plasma/kde-cli-tools/-/tree/edad9b66fd10a1a751bf56850c982e6ac805fbaf).

Imported by `ff1530c546d96507034cab66c61dc871713abafd` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `c7b12a87912ce5a658e3df4c6cc9c64a7cac8b75`. Manifest entry `MANIFEST.md:21`.

## SPDX evidence

Manifest license inventory: Artistic-2.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LGPL-2.0-only, LGPL-2.0-or-later, LGPL-2.1-only, LGPL-3.0-only, LicenseRef-KDE-Accepted-GPL, LicenseRef-KDE-Accepted-LGPL. `MANIFEST.md:21`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `Artistic-2.0` — `upstream/kde-cli-tools/kdesu/sudlg.h:5`
- `CC0-1.0` — `upstream/kde-cli-tools/plasma-open-settings/org.kde.plasma.settings.open.desktop:2`
- `GPL-2.0-only` — `upstream/kde-cli-tools/keditfiletype/kservicelistwidget.cpp:6`
- `GPL-2.0-only OR GPL-3.0-only` — `upstream/kde-cli-tools/keditfiletype/newtypedlg.h:4`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kde-cli-tools/kstart/kstart.h:7`
- `GPL-2.0-or-later` — `upstream/kde-cli-tools/kdeinhibit/main.cpp:6`
- `LGPL-2.0-only` — `upstream/kde-cli-tools/kioclient/kioclient.h:4`
- `LGPL-2.0-or-later` — `upstream/kde-cli-tools/kmimetypefinder/kmimetypefinder.cpp:5`
- `LGPL-2.1-only OR LGPL-3.0-only OR LicenseRef-KDE-Accepted-LGPL` — `upstream/kde-cli-tools/kioclient/urlinfo.h:4`
- `MIT` — `upstream/kde-cli-tools/kinfo/CMakeLists.txt:1`

## User-facing marks

Candidate marks from source labels, metadata and localized UI calls. Match against the eventual installed payload and rendered screens.

- `KDE` — `upstream/kde-cli-tools/kdesu/kdesu.cpp:92`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kde-cli-tools/CMakeLists.txt:15`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS Config IconThemes I18n KCMUtils KIO Service WindowSystem Parts CoreAddons OPTIONAL_COMPONENTS Su WidgetsAddons)` — `upstream/kde-cli-tools/CMakeLists.txt:51`
- `find_package(KF6DocTools ${KF6_MIN_VERSION})` — `upstream/kde-cli-tools/CMakeLists.txt:77`
- `find_package(Qt6 ${QT_MIN_VERSION} CONFIG REQUIRED COMPONENTS Widgets Svg DBus )` — `upstream/kde-cli-tools/CMakeLists.txt:33`
- `find_package(Qt6GuiPrivate ${QT_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kde-cli-tools/CMakeLists.txt:49`
- `find_package(Qt6Test ${QT_MIN_VERSION} CONFIG QUIET)` — `upstream/kde-cli-tools/CMakeLists.txt:39`

## KWin dependency

Yes for the cited feature path. It names a KWin service or KDE compositor protocol. An implementation of that interface may satisfy it. Component-wide startup requirements remain unverified.

- `QDBusMessage inhibitCall = QDBusMessage::createMethodCall(QStringLiteral("org.kde.KWin.NightLight"),` — `upstream/kde-cli-tools/kdeinhibit/main.cpp:77`
- `QStringLiteral("org.kde.KWin.NightLight"),` — `upstream/kde-cli-tools/kdeinhibit/main.cpp:79`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kde-cli-tools/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.Notifications` — `upstream/kde-cli-tools/kdeinhibit/main.cpp:85`
- `org.freedesktop.PowerManagement.Inhibit` — `upstream/kde-cli-tools/kdeinhibit/main.cpp:60`
- `org.freedesktop.ScreenSaver` — `upstream/kde-cli-tools/kdeinhibit/main.cpp:69`
- `org.kde.KWin.NightLight` — `upstream/kde-cli-tools/kdeinhibit/main.cpp:77`
- `org.kde.Konqueror.Main` — `upstream/kde-cli-tools/keditfiletype/keditfiletype.cpp:86`

## Disposition

`consume-stock` — Evaluate the stock component for the proposed system backend (mytop-system) role. A separate fork requires a demonstrated package, UI or compatibility gap. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:21`
