# Concat video editing

## When to use Concat

- Use Concat when the user asks to edit an existing video file with
  timeline work: trimming, splitting, joining clips, titles, captions,
  keyframes, effects, speed changes, or a polished export.

- Prefer plain ffmpeg for one-step jobs such as compressing, converting
  format, extracting audio, or a single straight cut, and for anything
  Concat fails at. Say which tool produced the file.

- Generate new footage with the video generation tool first when the
  user wants new scenes, then edit the result here if they ask.

## How to drive it

- Start the headless MCP server through the wrapper, never the raw
  binary, because the wrapper supplies the software Vulkan renderer
  that exports need on this GPU-less VM.

  `~/workspace/tools/concat/concat-mcp.sh`

- Talk MCP over stdio with newline-delimited JSON-RPC. Send
  `initialize` with protocol version `2025-06-18`, then
  `notifications/initialized`, then `tools/list` or `tools/call`.
  Keep one server process for a whole edit, because an open project
  lives in that process.

- Use the helper for single calls and as a reference client.

  `python3 ~/workspace/tools/concat/mcp_call.py list-tools`

  `python3 ~/workspace/tools/concat/mcp_call.py call media_probe '{"path":"/home/hatch/workspace/your_files/example.mp4"}'`

- Follow the verified flow for a new edit: `concat_version`,
  `media_probe` each source, `project_create` with the source frame
  size and rate, `media_import`, `timeline_read` for track ids,
  `clip_add`, then trim, split, title or effect tools, `project_save`,
  `export_start`, and `export_wait` until the job state is done.

- Read ids from each reply instead of guessing them. Import returns
  the media id as `createdId`, placing a clip returns the clip id as
  `createdId`, and track ids come from `timeline_read`.

- Keep projects and exports under the home folder. The headless server
  refuses writes outside it unless `CONCAT_MCP_ROOTS` allows more.

- Verify every export with ffprobe for duration, size and audio, and
  compress the result to a small easy-play file before sending it to
  the user, who has had trouble opening large videos in chat.

## Verified and unverified

- Verified on 2026-12-23 with Concat 0.2.14: headless initialize and
  tools/list with 50 tools, media_probe, project_create,
  media_import, clip_add, clip_trim, project_save, and an export of
  the first 3 seconds of a 720x1280 clip to H.264/AAC.

- Unverified: titles, captions, effects, keyframes, masks,
  stabilization, templates and preview frames exist as tools but were
  not exercised. Test on a copy before promising them.

- Auto-captions, voice and background-removal models are not
  downloaded. Ask the user before downloading any model, and state
  its size first.

- Concat is beta software. If an export fails or a tool errors, keep
  the project folder, report the exact error, and finish the job with
  ffmpeg instead of retrying blindly.

## Available connectors

- [Concat](~/workspace/custom-connectors/custom.concat/CONNECTOR.md)
  for the install source, version, checksum and commands.
