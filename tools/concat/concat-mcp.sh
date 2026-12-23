#!/bin/sh
# Launch Concat's headless MCP server with Mesa lavapipe (software Vulkan)
# from the user-local mesa/ extract, so exports work on this GPU-less VM.
BASE="$HOME/workspace/tools/concat"
export LD_LIBRARY_PATH="$BASE/mesa/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export VK_ICD_FILENAMES="$BASE/mesa/usr/share/vulkan/icd.d/lvp_icd.json"
export VK_DRIVER_FILES="$BASE/mesa/usr/share/vulkan/icd.d/lvp_icd.json"
exec "$BASE/squashfs-root/usr/bin/concat" --mcp headless "$@"
