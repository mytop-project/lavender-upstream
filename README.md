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


## Source evidence

`components/` records the 6.8.4 source audit, including pinned source
provenance, dependency calls and interface references. Its dispositions
are historical proposals: they do not establish which packages are currently
built, installed or commissioned. See the component owner's current
repository and exact release/acceptance evidence for those decisions.
The deferred integration matrix and container daemon notes in `docs/`
likewise describe historical, pinned observations, not deployment instructions.

To check the inventory and citation locations against the current imported
tree, run `python3 components/check-evidence.py --source HEAD`. Pin drift
reporting uses local Git objects, without fetching or modifying upstream
source. It verifies each retained import parent and exact subtree; unreferenced
annotated tag objects are not necessarily carried by a normal clone, so tag
bindings that cannot be independently checked are explicitly reported as
`tag-object-unavailable`. The manual Component evidence workflow selects and records an exact
source revision.
