# Archive Folder

This folder contains legacy scripts that have been replaced by the new modular architecture.

## Files:

### `analyze_channel.py`
**Status:** Replaced by `agents/channel_analyzer.py`

Original standalone script for analyzing TikTok channels. Functionality has been refactored into a modular agent.

### `main.py`
**Status:** Replaced by `agents/researcher.py` + `agents/script_writer.py` + `run.py`

Original script that combined researcher and script writer. Now split into separate agent modules with a unified CLI.

### `debug_tiktok.py`
**Status:** Debugging script (no longer needed)

Used for debugging TikTok API integration issues.

### `list_models.py`
**Status:** Debugging script (no longer needed)

Used for listing available Gemini models when resolving API naming issues.

### `test_imports.py`
**Status:** Test script (no longer needed)

Used to verify library imports after the restructure. Tests passed successfully.

---

## Why These Files Were Archived:

The project was restructured from standalone scripts to a modular multi-agent architecture. These files represent the old approach but are kept for reference and historical context.

**Current structure** uses:
- `agents/` - Modular agent functions
- `utils/` - Shared utilities
- `run.py` - Unified CLI entry point
