# Meridian mods

The mod catalogue for [Meridian](https://github.com/10yukine/meridian), the phone version of Horizon.
It lists **61 projects** (45 mods, 9 shaders, 5 resource packs, 2 data packs) in **68 files**, all of which
run without a compiler, so they work on a phone.

The catalogue is one file, [`index.json`](https://10yukine.github.io/meridian-mods/index.json), on GitHub Pages.
Each file it lists is a release asset of this repository (tag `<id>-<version>`).

## Where the mods come from

These mods were made for Horizon and were listed in Horizon's mod registry, which is offline. This catalogue
keeps the ones Meridian can use and **mirrors each file unchanged** (except Horizon's four official mods, which were rebuilt from their MIT source: see [sources/](sources/)), checked against the size and SHA-256 the
entry pins. Where every file came from is in [SOURCES.md](SOURCES.md).

- **Every mod keeps its own licence and belongs to its authors.** The licence, authors and a link to the
  author's source are in each entry (`mods/<id>.toml`) and in the index. Its icon and screenshots are part of
  the listing and carry the same licence. Meridian is not the author of any of them, and a listing is not an
  endorsement.
- Mods are provided as they are, without warranty, by their authors.
- Left out: native (compiled) mods, which can't run on a phone; projects whose files no longer exist anywhere;
  and projects whose licence doesn't allow a mirror (this includes non-commercial licences such as CC-BY-NC-SA-4.0: the catalogue lists only licences that allow any use). [SOURCES.md](SOURCES.md) lists each with the reason.

## Take-down requests

If you made one of these and want it removed, or want a licence, credit or description fixed, open an
[issue](https://github.com/10yukine/meridian-mods/issues/new) naming the entry. A listing is removed on request,
and the file is also added to `revoked.toml` so installed copies are switched off.

## New submissions

Not open yet. There is no review process for new mods, so this catalogue only holds what was mirrored from
Horizon's registry, plus Meridian's own mods later.

## How it is built

`cargo horizon-mod registry build <this checkout> --files <dir of files named by SHA-256> --out index.json
--release https://github.com/10yukine/meridian-mods/releases/download/ --site https://10yukine.github.io/meridian-mods/`
(the `cargo-horizon-mod` tool from Meridian's repository) reads every file's own manifest for its API, side and
capabilities. The index is not signed: the client trusts it over HTTPS and checks every file against the size and
SHA-256 listed in it (and against the author's minisign signature for the entries that have a key).

`python tools/check_index.py [--download N]` checks the published index with the standard library only.

## Licence

The MIT licence in [LICENSE](LICENSE) covers only the tooling and documentation written for this repository.
It does not apply to the mods.
