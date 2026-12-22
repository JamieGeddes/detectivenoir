"""Fetch CC0 surface scans from Poly Haven. Surfaces only: all models are built in tools/blender."""
import json, pathlib, urllib.request
from concurrent.futures import ThreadPoolExecutor

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets/textures"
# local name -> (Poly Haven id, resolution)
SURFACES = {
    "floorboards": ("old_wood_floor", "2k"), "stage": ("wood_floor_worn", "2k"),
    "walnut": ("american_walnut_veneer", "2k"), "mahogany": ("rosewood_veneer1", "2k"),
    "plaster": ("painted_plaster_wall", "2k"), "ceiling": ("white_plaster_02", "1k"),
    "brick_red": ("red_brick_03", "2k"), "brick_dark": ("dark_brick_wall", "2k"),
    "brick_brown": ("brown_brick_02", "2k"),
    "asphalt": ("asphalt_02", "2k"), "cobble": ("cobblestone_floor_08", "2k"),
    "paving": ("concrete_pavement", "2k"), "concrete": ("concrete_wall_008", "2k"),
    "limestone": ("large_sandstone_blocks_01", "2k"),
    "marble": ("marble_01", "2k"), "velvet": ("velour_velvet", "1k"),
    "leather": ("brown_leather", "1k"), "carpet": ("dirty_carpet", "1k"),
    "jacquard": ("quatrefoil_jacquard_fabric", "1k"),
    "painted_metal": ("blue_metal_plate", "1k"), "worn_metal": ("metal_plate", "1k"),
    "rust": ("rusty_metal_02", "1k"), "corrugated": ("corrugated_iron", "1k"),
    "roofing": ("tarred_gravel", "2k"), "crate": ("wood_planks_grey", "1k"),
}
UA = {"User-Agent": "texture-fetch/1.0"}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()

def fetch(item):
    name, (pid, res) = item
    try:
        files = json.loads(get(f"https://api.polyhaven.com/files/{pid}"))
        for key, suffix in (("Diffuse", "albedo"), ("nor_gl", "normal"), ("arm", "arm")):
            dst = OUT / f"{name}_{suffix}.jpg"
            if not dst.exists():
                dst.write_bytes(get(files[key][res]["jpg"]["url"]))
        return f"ok   {name}"
    except Exception as e:
        return f"FAIL {name} ({pid}): {e!r}"

if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        print("\n".join(ex.map(fetch, SURFACES.items())))
