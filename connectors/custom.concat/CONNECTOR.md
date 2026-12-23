# Concat

Open-source video editor (CapCut alternative) with a built-in MCP
server. Installed 2026-12-23 at the user's request so Muse can edit
videos for them. Repo: https://github.com/jub0t/Concat
MCP docs: https://github.com/jub0t/Concat/blob/main/docs/MCP.md

## Install

- Version: 0.2.14 (release v0.2.14, published 2026-12-09), beta.
- Source: official GitHub release asset
  `Concat-0.2.14-x86_64.AppImage` (143,313,400 bytes) from
  https://github.com/jub0t/Concat/releases/download/v0.2.14/Concat-0.2.14-x86_64.AppImage
- SHA256 verified against the release `SHA256SUMS`:
  `962a36402351b4d8c2d87f280094ec28628c184ccf36810fefb08138f34e26e8` (OK).
- Location: `~/workspace/tools/concat/`. The AppImage cannot mount on
  this VM (no FUSE), so it was unpacked with `--appimage-extract` to
  `squashfs-root/`; the binary is
  `~/workspace/tools/concat/squashfs-root/usr/bin/concat`.
- No sudo and no system directories were used. No optional AI models
  (captions, voice, cutout) were downloaded.

## Software renderer

Exports and preview frames need a GPU or Mesa lavapipe. This VM has
no GPU, and the first export failed with "no GPU or software renderer
is available to draw with". Fix kept inside the user directory:

- Downloaded Ubuntu's official `mesa-vulkan-drivers`
  25.2.8-0ubuntu0.24.04.5 amd64 .deb from archive.ubuntu.com
  (sha256 `899f3708357e1cec871de41f34ab62303ea003f1fff2a41999b792af5e09e065`)
  and extracted it to `~/workspace/tools/concat/mesa/`.
- `~/workspace/tools/concat/concat-mcp.sh` sets `LD_LIBRARY_PATH`,
  `VK_ICD_FILENAMES` and `VK_DRIVER_FILES` to that extract's lavapipe
  ICD, then execs `concat --mcp headless`. Always launch through it.

## Commands

```bash
# MCP server (stdio, newline-delimited JSON-RPC)
~/workspace/tools/concat/concat-mcp.sh

# List the 50 MCP tools / call one tool
python3 ~/workspace/tools/concat/mcp_call.py list-tools
python3 ~/workspace/tools/concat/mcp_call.py call concat_version '{}'

# Version check
~/workspace/tools/concat/squashfs-root/usr/bin/concat --version

# End-to-end smoke test (probe, create, import, trim, export)
python3 ~/workspace/tools/concat/test_edit.py
```

## Verified 2026-12-23

- `--version` prints `concat 0.2.14`; no missing shared libraries.
- MCP headless initialize (protocol 2025-06-18) and tools/list: 50
  tools, mode `headless`, writes restricted to the home folder.
- Full edit flow on `~/workspace/your_files/christmas-tap-dance.mp4`:
  media_probe (12.0s, 720x1280, 24fps, AAC), project_create,
  media_import, clip_add, clip_trim to 3.0s, project_save,
  export_start and export_wait done (72 frames). Output
  `~/workspace/tools/concat/test-output.mp4`, 884,688 bytes,
  H.264 720x1280 24fps plus AAC, duration 3.00s per ffprobe.

## Limits

- Beta software; the GUI window was not tested and is not needed.
- Titles, captions, effects, keyframes, masks, stabilization,
  templates and preview_frame are present but untested here.
- Caption, voice and background-removal features need model
  downloads that have not been fetched; ask the user first.
- Software rendering is slower than a GPU for long or 4K exports.
- Fall back to ffmpeg for simple cuts, compression and conversion,
  or whenever a Concat export fails.

## Related skills

- `concat_video_editing` at
  `~/workspace/custom-skills/concat_video_editing/SKILL.md`
