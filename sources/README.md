# Sources of the rebuilt Horizon mods

FPS Counter, Zoom, Coordinates HUD and Keystrokes are Horizon's own WebAssembly mods (MIT, Ludovic Marie and the
Horizon contributors). Horizon's registry that served their files is offline, so the files in this catalogue were
**rebuilt from this source** with Meridian's `cargo-horizon-mod`. They are not the original files: their SHA-256
differs from the one Horizon listed.

Each folder is Horizon's source as it was in `horizon-mods/native/<name>`, unchanged. Two things were different when
building:

- `Cargo.toml`: `horizon-mod-api` pointed at `.horizon/sdk/...` (Horizon's signed SDK download, gone). The build used
  `crates/horizon-mod-api` from Meridian's repository instead (same API), and the `[package.metadata.horizon]` pin
  and its comment were dropped; a `[workspace]` table was added.
- `horizon-mod.toml`: the tool rewrites `[wasm] sha512` for the new build.

To build one, place the folder under a checkout of Meridian (for example `mods/<name>`), make those two changes and run
`cargo-horizon-mod build --wasm` in it.
