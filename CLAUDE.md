# CLAUDE.md — 404 Embassy Atlas

AI assistant reference for the Eric-embassy-atlas repository.

---

## Project Overview

The **404 Embassy Atlas** is an open-source data visualization tool that maps the emerging ecosystem of network states, charter cities, DAOs, and para-political entities onto a 2D coordinate plane. Entities are assessed and positioned using the **EPNC Protocol (Embassy Protocol for Network Cartography)**, producing high-resolution PNG landscape visualizations.

This is a lean, data-driven Python project — not a web app, API, or package. It is a single script that reads structured JSON data, composites entity logos onto a coordinate plot, and exports a PNG.

---

## Repository Structure

```
Eric-embassy-atlas/
├── main.py                        # Single source file — the entire visualization pipeline
├── epnc_atlas_15.json             # Active dataset (15 entities, EPNC v1.1)
├── epnc_atlas_v1.0_final.json     # Archive dataset (3 entities, v1.0 reference)
├── requirements.txt               # Python dependencies
├── README.md                      # Project overview and protocol summary
├── LICENSE                        # MIT License
├── images/                        # Entity logos and category icons (PNG files)
│   ├── prospera-zede-cc-01.png    # Named by entity_id
│   ├── praxis-cc-01.png
│   └── ...                        # One PNG per entity_id
└── output/                        # Generated visualization exports
    ├── network_societies_landscape_2d.png   # Active output (2D, 300 DPI)
    └── network_societies_landscape.png      # Legacy output (3D attempt)
```

---

## Technology Stack

- **Language:** Python 3.11+
- **Visualization:** `matplotlib` (static 2D rendering, `OffsetImage`/`AnnotationBbox` for logo placement)
- **Image processing:** `Pillow` (RGBA transparency compositing, RGBA → RGB conversion)
- **Data handling:** `pandas` (JSON → DataFrame), `json` (stdlib)
- **Interactive viz (unused):** `plotly` is in requirements.txt but not used in current `main.py`

**Install dependencies:**
```bash
pip install -r requirements.txt
```

---

## Running the Project

```bash
python3 main.py
```

This will:
1. Load entity data from `epnc_atlas_15.json`
2. Read logo PNGs from `images/`
3. Render logos at their EPNC Layer 1 coordinates
4. Save the output to `output/network_societies_landscape_2d.png` at 300 DPI
5. Display the plot interactively

There is no build step, no CLI arguments, and no test suite.

---

## Configuration (top of main.py)

All runtime settings are hardcoded constants at lines 8–13:

```python
DATA_FILE = 'epnc_atlas_15.json'    # Source dataset
IMAGE_FOLDER = 'images/'             # Logo directory
OUTPUT_FILE = 'output/network_societies_landscape_2d.png'
IMAGE_SCALE = 0.06                   # Legacy scale param (unused in current logic)
BG_COLOR = (255, 255, 255)           # White background for RGBA compositing
```

`TARGET_DISPLAY_HEIGHT = 26` (line 67) controls logo visual size in pixels on the plot. Adjust this to resize all logos uniformly.

---

## Data Schema (EPNC v1.1)

Each entity in the JSON datasets follows this structure:

```json
{
  "entity_id": "prospera-zede-cc-01",
  "entity_name": "Prospera",
  "version": "1.1",
  "snapshot_date": "2025-06-30",
  "assessed_by": "EricMiki",
  "layer1_coordinates": {
    "modus_operandi_score": -0.5,
    "genesis_locus_score": 0.5,
    "sovereignty_level": 3
  },
  "layer2_profile": {
    "identity": {
      "primary": "SEZ",
      "secondary": []
    },
    "primary_vectors": ["AUGMENT"],
    "secondary_vectors": ["NARRATE"],
    "signal_markers": [],
    "scale": {
      "community": "",
      "capital": "",
      "legal_status": ""
    }
  },
  "notes": ""
}
```

### Layer 1 Coordinates (plot axes)

| Field | Axis | Range | Meaning |
|---|---|---|---|
| `modus_operandi_score` | X | -1.0 to +1.0 | Narrative (-1) ← → Protocol (+1) |
| `genesis_locus_score` | Y | -1.0 to +1.0 | Emergent (-1) ← → Architected (+1) |
| `sovereignty_level` | Z (unused in 2D) | 0–4 | Virtual (0) → Sovereign Ambition (4) |

### Layer 2 Profile

- **identity.primary**: Entity type classification — one of: `SEZ`, `DAO`, `Community`, `Diaspora`, `Protocol`, `Startup`, `State`
- **primary_vectors / secondary_vectors**: Operational modes — subset of: `NARRATE`, `BUILD`, `AUGMENT`, `CONVENE`, `FUND`, `COORDINATE`
- **signal_markers**: Optional tags (currently empty for all entities)
- **scale**: Community size, capital raised, legal status (currently unpopulated)

---

## Entity ID Conventions

Entity IDs follow kebab-case with a type suffix:

- Format: `{name}-{type}-{index}` → e.g., `prospera-zede-cc-01`, `logos-cc-01`
- The logo PNG filename **must match** the `entity_id` exactly: `images/{entity_id}.png`
- Note: some existing IDs inconsistently use capitalization (e.g., `Draper-Nation-cc-01`, `Palau-cc-01`) — new entries should use all-lowercase kebab-case

---

## Adding a New Entity

1. **Assess the entity** against the EPNC v1.1 protocol (see [Protocol Documentation](https://github.com/raysvitla/404-embassy-atlas/wiki/The-Embassy-Protocol-for-Network-Cartography-(EPNC)-v1))
2. **Add a JSON object** to `epnc_atlas_15.json` following the schema above
3. **Add the logo PNG** to `images/` named exactly `{entity_id}.png` (e.g., `my-entity-cc-01.png`)
   - Logo should be a square or near-square PNG with transparency (RGBA preferred)
   - The script composites transparency onto white automatically
4. **Run `python3 main.py`** to regenerate the visualization and verify placement

---

## Code Architecture (main.py)

The script is procedural with one helper function:

| Section | Lines | Purpose |
|---|---|---|
| Imports & config | 1–16 | Constants, library imports, output dir creation |
| Data loading | 18–29 | JSON → pandas DataFrame with x/y/image_path columns |
| `load_logo()` | 32–40 | Opens PNG, composites RGBA onto white, returns RGB image |
| Plot setup | 42–64 | Matplotlib figure, axes, arrows through origin, labels/title |
| Logo plotting loop | 66–89 | Iterates DataFrame rows, places `AnnotationBbox` at (x, y), adds text label below |
| Export | 92–95 | `tight_layout()`, save at 300 DPI, `plt.show()` |

Errors in the logo loop are caught per-entity and printed, so one missing image won't crash the script.

---

## Images Directory

- Entity logos: `{entity_id}.png` — must match the JSON `entity_id` field exactly
- Category icons: `Charter_City_404embassy_atlas.png`, `DAO_404embassy_atlas.png`, `SEZ_404embassy_atlas.png`, etc. — generic type markers (not currently used by main.py but present as assets)
- `SOVS-cc-01.png` is notably large (3.6 MB) — compress if adding similar high-res images

---

## Git Conventions

- **Active branch pattern:** `claude/<description>-<id>` for AI-assisted work
- **Commit style:** Short, descriptive messages in past tense (e.g., `"Cleaned the graph"`, `"Made it for 15 first examples"`)
- **No CI/CD**: No GitHub Actions workflows — all verification is manual via script execution
- **Community contributions**: Submitted via GitHub issues using `.github/ISSUE_TEMPLATE/new_entity_suggestion.yml`

---

## What This Project Does Not Have

- No tests, no test framework
- No build system (no Makefile, pyproject.toml, setup.py)
- No environment variables or `.env` files
- No web server, API, or database
- No linting or formatting configuration
- No Docker setup
- `plotly` is in `requirements.txt` but unused — likely a leftover from an earlier 3D visualization attempt

---

## License

MIT License — Copyright 2025 Ray Svitla / Dazmitry Leukavets
