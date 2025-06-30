import json
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from PIL import Image, ImageOps
import os

# --- Config ---
DATA_FILE = 'epnc_atlas_15.json'
IMAGE_FOLDER = 'images/'
OUTPUT_FILE = 'output/network_societies_landscape_2d.png'
IMAGE_SIZE = (64, 64)
IMAGE_SCALE = 0.4
BG_COLOR = (255, 255, 255)  # white background

# Ensure output folder exists
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

# --- Load JSON data ---
with open(DATA_FILE, 'r') as f:
    entities = json.load(f)

# Convert to DataFrame
df = pd.DataFrame([{
    "id": e["entity_id"],
    "name": e["entity_name"],
    "x": e["layer1_coordinates"]["modus_operandi_score"],
    "y": e["layer1_coordinates"]["genesis_locus_score"],
    "image_path": os.path.join(IMAGE_FOLDER, f"{e['entity_id']}.png")
} for e in entities])

# --- Image Preprocessing ---
def prepare_logo(image_path, size=(64, 64), bg_color=(255, 255, 255)):
    img = Image.open(image_path).convert("RGBA")

    # Add solid background if transparency
    if img.mode == "RGBA":
        background = Image.new("RGBA", img.size, bg_color + (255,))
        img = Image.alpha_composite(background, img)

    # Trim border (including transparent/white space)
    img = ImageOps.crop(img, border=0)

    # Resize to target size
    img = ImageOps.fit(img, size, Image.LANCZOS)
    return img.convert("RGB")

# --- Plotting ---
fig, ax = plt.subplots(figsize=(10, 8))

# Axis setup
ax.set_xlabel("Modus Operandi\n(Narrative ←→ Protocol)", fontsize=12)
ax.set_ylabel("Genesis Locus\n(Emergent ←→ Architected)", fontsize=12)
ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)
ax.axhline(0, color='gray', linestyle='--', linewidth=0.5)
ax.axvline(0, color='gray', linestyle='--', linewidth=0.5)
ax.set_title("Network Societies Landscape", fontsize=14, pad=20)

# Plot logos and labels
for _, row in df.iterrows():
    try:
        img = prepare_logo(row['image_path'], size=IMAGE_SIZE, bg_color=BG_COLOR)
        imagebox = OffsetImage(img, zoom=IMAGE_SCALE)
        ab = AnnotationBbox(imagebox, (row['x'], row['y']), frameon=False)
        ax.add_artist(ab)

        # Add project label below icon
        ax.text(
            row['x'], row['y'] - 0.06,
            row['name'],
            ha='center', va='top',
            fontsize=8, color='black'
        )
    except Exception as e:
        print(f"Error loading image for {row['id']}: {e}")

# Finalize and export
plt.tight_layout()
plt.savefig(OUTPUT_FILE, dpi=300)
plt.show()
