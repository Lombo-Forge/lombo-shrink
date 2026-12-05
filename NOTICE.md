# Notice

Copyright (C) 2026 Lombo-Forge contributors. Licensed under the GNU General Public License v3.0
(see [LICENSE](LICENSE)).

Not affiliated with or endorsed by the Jellyfin project. "Jellyfin" is used only to say what this
works with.

## Credits

- Cinzel (type for the banner and icon artwork): SIL Open Font License 1.1.
- Encoding and checking are done by [FFmpeg](https://ffmpeg.org)'s `ffmpeg` and `ffprobe` (LGPL-2.1-or-later; builds with
  GPL parts are GPL-2.0-or-later), run as separate programs. The container image installs Debian's `ffmpeg` package, a
  GPL build whose source is available from Debian. No FFmpeg code is included in this repository.
- The optional quality probe (`QUALITY_PROBE=true`) measures picture quality with VMAF (BSD-2-Clause-Patent) through
  ffmpeg's `libvmaf` filter. No VMAF code is included.
- With `SHIP_TARGET` set, files go from the PC to the server with `ssh` and `scp` ([OpenSSH](https://www.openssh.com), BSD-style licences), run
  as separate programs; both commands are settings. No OpenSSH code is included.
- Talks to Jellyfin (GPL-2.0), Sonarr (GPL-3.0) and Radarr (GPL-3.0) over their HTTP APIs, as documented by those projects. No code from them is included.
