# kde-gtk-config

Pinned source v6.8.4 from annotated tag object `d9e6a5515a8ba2e7b2e12fc7fe25514ae2fe7f1c`, which resolves to commit `20c6849a4ed188d87b40a01e269ffdae59336cba` in [the upstream repository](https://invent.kde.org/plasma/kde-gtk-config/-/tree/20c6849a4ed188d87b40a01e269ffdae59336cba).

Imported by `c08fe93adcc9cad4624fa7fb47ae406f11244d03` into source snapshot `7cbd72b74b9add7adf94ba0f5437f3807ee62dd2`. The embedded subtree and retained upstream parent share tree `b951f5be9c064ad5bd348e71b1886d05e01898db`. Manifest entry `MANIFEST.md:22`.

## SPDX evidence

Manifest license inventory: BSD-2-Clause, BSD-3-Clause, CC0-1.0, GPL-2.0-only, GPL-2.0-or-later, GPL-3.0-only, LicenseRef-KDE-Accepted-GPL. `MANIFEST.md:22`

Observed source SPDX expressions, one example per expression. Distribution obligations remain subject to a shipped-file review.

- `BSD-2-Clause` — `upstream/kde-gtk-config/cmake/modules/FindXSettingsd.cmake:9`
- `BSD-3-Clause` — `upstream/kde-gtk-config/cmake/modules/FindSass.cmake:32`
- `GPL-2.0-only OR GPL-3.0-only OR LicenseRef-KDE-Accepted-GPL` — `upstream/kde-gtk-config/kded/gtkconfig.h:5`
- `GPL-2.0-or-later` — `upstream/kde-gtk-config/kded/kwin_bridge/decorationpalette.h:9`

## User-facing marks

No literal mark surfaced in the scanned UI fields. Translations, artwork and installed surfaces remain unverified. `MANIFEST.md:22`

## Build dependencies

Observed CMake discovery calls. Required, optional and conditional dependencies follow their source conditions. Package resolution and transitive dependencies remain unverified.

- `find_package(ECM ${KF6_MIN_VERSION} REQUIRED NO_MODULE)` — `upstream/kde-gtk-config/CMakeLists.txt:13`
- `find_package(GSettingSchemas REQUIRED)` — `upstream/kde-gtk-config/CMakeLists.txt:32`
- `find_package(KDecoration3 REQUIRED)` — `upstream/kde-gtk-config/CMakeLists.txt:31`
- `find_package(KF6 ${KF6_MIN_VERSION} REQUIRED COMPONENTS ColorScheme CoreAddons Config GuiAddons DBusAddons WindowSystem)` — `upstream/kde-gtk-config/CMakeLists.txt:29`
- `find_package(PkgConfig REQUIRED)` — `upstream/kde-gtk-config/CMakeLists.txt:30`
- `find_package(PkgConfig)` — `upstream/kde-gtk-config/cmake/modules/FindGSettingSchemas.cmake:1`
- `find_package(Qt6 ${QT_MIN_VERSION} REQUIRED NO_MODULE COMPONENTS DBus Svg)` — `upstream/kde-gtk-config/CMakeLists.txt:28`
- `find_package(Sass REQUIRED)` — `upstream/kde-gtk-config/CMakeLists.txt:33`
- `find_package(XSettingsd)` — `upstream/kde-gtk-config/CMakeLists.txt:34`
- `pkg_check_modules(GIO REQUIRED IMPORTED_TARGET gio-2.0)` — `upstream/kde-gtk-config/CMakeLists.txt:39`
- `pkg_check_modules(GLib2 REQUIRED IMPORTED_TARGET glib-2.0)` — `upstream/kde-gtk-config/CMakeLists.txt:37`
- `pkg_check_modules(GObject REQUIRED IMPORTED_TARGET gobject-2.0)` — `upstream/kde-gtk-config/CMakeLists.txt:38`
- `pkg_check_modules(GTK+3 REQUIRED IMPORTED_TARGET gtk+-3.0)` — `upstream/kde-gtk-config/CMakeLists.txt:36`
- `pkg_check_modules(PC_GLIB2 REQUIRED glib-2.0)` — `upstream/kde-gtk-config/cmake/modules/FindGSettingSchemas.cmake:3`

## KWin dependency

Yes for the cited integration path. Its build, plugin or launch declaration names KWin directly.

- `KWin::Decoration::DecorationPalette m_pallete;` — `upstream/kde-gtk-config/kded/kwin_bridge/dummydecoratedclient.h:76`

## Wayland interfaces

No protocol identifier surfaced in the scanned source. Toolkit-mediated Wayland usage remains unverified. `upstream/kde-gtk-config/CMakeLists.txt:1`

## D-Bus interfaces

Observed service and interface identifiers. Installation, activation and call paths remain unverified.

- `org.freedesktop.DBus.Properties` — `upstream/kde-gtk-config/kded/gsd-xsettings-manager/gsd-xsettings-manager.cpp:38`
- `org.gtk.Settings` — `upstream/kde-gtk-config/kded/gsd-xsettings-manager/org.gtk.Settings.xml:2`
- `org.kde.GtkConfig` — `upstream/kde-gtk-config/kded/gtkconfig.cpp:44`

## Disposition

`fork-later` — Review adaptation of the proposed look and feel (mytop-ui-tokens) role after the core shell is verified. Defer a separate package pending ownership and runtime acceptance. This is a historical audit recommendation, not a current package or service decision. `MANIFEST.md:22`
