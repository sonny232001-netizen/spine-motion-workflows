# Build a lightweight preview library

## Discover

Walk the requested roots only. Exclude cache, backup, auto-save and proxy roots. Give each entry a stable identifier derived from the library root label, relative source path and internal item identity. A display name alone can collide across packs. Store relative paths and a root map so the library can move between drives.

Inspect all exported skeletons, animation names and requested skins. An animation is identified by the tuple project / skeleton / skin / clip. Index an AE project separately from its named comps and any existing preview files. Match normalized exact names before a fuzzy suggestion. A contact sheet or a folder of frames can identify an action but cannot prove which source timeline authored it.

## Generate

Build a small pilot across different pack types. Precompute one representative thumbnail per entry and a short proxy only where useful. Record the source fps and any proxy playback conversion. Keep a transparent master separate from the opaque preview. For AE, snapshot item references before inserting wrappers. Run in an isolated workspace and keep original queue and project state intact. A batch that mutates an item collection while enumerating it can skip trailing items.

Bound worker count. Invalidate by revision, dependencies, export settings and tool version. Track pending, rendered, failed, missing and substituted separately. Resume with the uncovered set after interruption. A completed process, existing directory or zero-byte file is insufficient evidence. Decode a frame and check duration. Keep replacements marked as previews.

## Browse and hand off

Virtualize large grids, lazy-load posters and play one hovered or focused clip. Release the previous decoder. Use a short debounce and a small bounded memory cache. Support search by pack and clip, large selected preview, keyboard navigation and open-source-folder actions. Keep source access local. A portable viewer should still display cached media when the original editor is absent.

Count the inventory and compare it with successful renders plus explained gaps. Test two identically named clips, a missing dependency, a moved library and a cold start. Record first usable grid time and playback responsiveness on target hardware.
