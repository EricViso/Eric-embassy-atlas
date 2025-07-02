import json
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
from PIL import Image
import os

# --- Config ---
DATA_FILE = 'epnc_atlas_15.json'
IMAGE_FOLDER = 'images/'
OUTPUT_FILE = 'output/network_societies_landscape_2d.png'
IMAGE_SCALE = 0.06  # control visual size without reducing resolution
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
def load_logo(image_path, bg_color=(255, 255, 255)):
    img = Image.open(image_path).convert("RGBA")

    # Add white background if image has transparency
    if img.mode == "RGBA":
        background = Image.new("RGBA", img.size, bg_color + (255,))
        img = Image.alpha_composite(background, img)

    return img.convert("RGB")

# --- Clean plot setup ---
fig, ax = plt.subplots(figsize=(10, 8))
ax.set_facecolor('white')
ax.set_xlim(-1, 1)
ax.set_ylim(-1, 1)

# Remove ticks, spines, and grid
ax.set_xticks([])
ax.set_yticks([])
for spine in ax.spines.values():
    spine.set_visible(False)

# Draw double-headed arrows through origin
arrowprops = dict(arrowstyle="<->", linewidth=1, color="black")
ax.annotate('', xy=(1, 0), xytext=(-1, 0), arrowprops=arrowprops)  # X-axis
ax.annotate('', xy=(0, 1), xytext=(0, -1), arrowprops=arrowprops)  # Y-axis

# Axis labels at bottom and left
ax.set_xlabel("Modus Operandi (Narrative ←→ Protocol)", fontsize=11, labelpad=15)
ax.set_ylabel("Genesis Locus (Emergent ↑ Architected ↓)", fontsize=11, labelpad=15)

# Optional: keep or remove the main title
ax.set_title("Network Societies Landscape", fontsize=14, pad=20)

# Plot logos and labels
TARGET_DISPLAY_HEIGHT = 26  # how tall logos should look (in pixels on plot)

for _, row in df.iterrows():
    try:
        img = load_logo(row['image_path'])  # keep using high-res image
        img_width, img_height = img.size

        # Calculate zoom factor for uniform visual height
        zoom = TARGET_DISPLAY_HEIGHT / img_height

        imagebox = OffsetImage(img, zoom=zoom)
        ab = AnnotationBbox(imagebox, (row['x'], row['y']), frameon=False)
        ax.add_artist(ab)

        # Label below icon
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
