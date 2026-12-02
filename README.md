# mytop-plasma

Pinned Plasma 6.8.4 source collection for Onii Lavender (Linux desktop) and
Onii Lilac (Linux mobile). Each KDE Plasma component is imported under
`upstream/<name>` as a git subtree of its upstream `v6.8.4` tag, with the
upstream history, licence texts, SPDX markers and copyright notices intact.

KWin is kept here as a read-only behavioural reference. Carabiner
(`mytop-compositor`) is the compositor, and neither `kwin_wayland` nor KWin
effects are needed to start a Mytop session.

`MANIFEST.md` records, for every component: its role, upstream URL and commit,
licence, and whether Mytop builds it, ships it or keeps it for reference.

A component graduates to its own repository when Mytop starts patching it.
Plasma Workspace and Plasma Mobile already have their own forks.

Licences stay with each component. See the `LICENSES` directory and SPDX
headers inside each `upstream/<name>` tree. Do not edit files under `upstream/`
here; changes belong in a component fork or an overlay patch.
