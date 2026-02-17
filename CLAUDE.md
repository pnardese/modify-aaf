# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Scripts for extracting metadata (markers, clips, notes) from Avid AAF files using OpenTimelineIO and pyaaf2.

## Environment Setup

Uses Python 3.11 venv. Activate with:
```bash
source .venv/bin/activate
```

Key dependencies: `opentimelineio`, `otio-aaf-adapter`, `pyaaf2`

## Running Scripts

```bash
# Convert AAF to OTIO JSON format
python read_aaf.py input.aaf [output.otio]

# Extract markers and clip notes to JSON
python read_aafv2.py input.aaf -o output.json

# Extract main timeline summary (video clips only)
python read_notes.py input.aaf -o output.txt
```

## Architecture

- **read_aaf.py**: Simple OTIO conversion wrapper - reads AAF via `otio.adapters.read_from_file()` and writes OTIO JSON
- **read_aafv2.py**: Direct pyaaf2 usage for detailed metadata extraction (markers from EventMobSlot, clip notes from MasterMob attributes)
- **read_notes.py**: Extracts main timeline by finding the longest CompositionMob, filters to picture tracks only

## AAF Concepts

- `CompositionMob`: Represents timelines/sequences. Find the main one via longest duration.
- `EventMobSlot`: Contains markers (DescriptiveMarker instances)
- `SourceClip`: Individual clips on tracks. Source metadata in linked MasterMob.
- Timecode conversion: Frames to TC using `edit_rate` from slot and `start` offset from Timecode component
