"""Copy bag photos from the source folder into kyo/static/images/bags/ with
clean model/variant names and write the photo map."""
import os, json, shutil

SRC = r"C:\Users\WARRIOR\Desktop\bags"
DEST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "static", "images", "bags")

# photo id (sort order) -> original filename
PHOTOS = [
    "5800891643434044664.jpg", "5810188276239897081.jpg",
    "5827794558366977489.jpg", "5827794558366977493.jpg", "5827794558366977495.jpg",
    "5827794558366977496.jpg", "5827794558366977497.jpg", "5827794558366977498.jpg",
    "5827794558366977500.jpg", "5827794558366977501.jpg", "5827794558366977503.jpg",
    "5827794558366977517.jpg", "5827794558366977518.jpg", "5827794558366977519.jpg",
    "5827794558366977520.jpg", "5827794558366977521.jpg", "5827794558366977558.jpg",
    "5827794558366977559.jpg", "5827794558366977560.jpg",
    "5841667392927370774.jpg", "5841667392927370775.jpg",
    "6028460674591165302.jpg",
    "636961376_122216618588497512_7137643828277297531_n.jpg",
    "640441815_122216618108497512_4651713446882845579_n.jpg",
    "640863705_17953920549074660_8812569398006421779_n.jpg",
    "641271778_17953920573074660_3627785435029520345_n.jpg",
    "641405607_122216619230497512_4310478146048333791_n.jpg",
    "644388091_122217639464497512_1326611192289095343_n.jpg",
    "WhatsApp Image 2026-02-28 at 23.02.43.jpeg",
    "WhatsApp Image 2026-02-28 at 23.03.09.jpeg",
    "WhatsApp Image 2026-02-28 at 23.03.11.jpeg",
    "WhatsApp Image 2026-02-28 at 23.03.16.jpeg",
    "WhatsApp Image 2026-02-28 at 23.03.18.jpeg",
    "WhatsApp Image 2026-02-28 at 23.03.22.jpeg",
    "WhatsApp Image 2026-02-28 at 23.03.24.jpeg",
    "WhatsApp Image 2026-02-28 at 23.05.59 (1).jpeg",
    "WhatsApp Image 2026-02-28 at 23.05.59.jpeg",
    "WhatsApp Image 2026-02-28 at 23.06.01 (1).jpeg",
    "WhatsApp Image 2026-02-28 at 23.06.01.jpeg",
]
assert len(PHOTOS) == 39, len(PHOTOS)
id_of = {name: f"{i+1:02d}" for i, name in enumerate(PHOTOS)}

# model -> list of photo ids (best-effort grouping by posting session)
GROUPS = {
    1: ["03", "04", "05", "06", "07", "08"],
    2: ["09", "10", "11", "12", "13", "14"],
    3: ["15", "16", "17", "18", "19", "01"],
    4: ["29", "30", "31", "32", "33", "34"],
    5: ["35", "36", "37", "38", "39"],
    6: ["23", "24", "25", "26", "27", "28"],
    7: ["02", "20", "21", "22"],
}

# verify all 39 ids used once
used = [p for g in GROUPS.values() for p in g]
assert len(used) == 39, len(used)
assert len(set(used)) == 39

photo_map = {}
for model, ids in GROUPS.items():
    for idx, pid in enumerate(ids, 1):
        orig = PHOTOS[int(pid) - 1]
        new = f"m{model}_{idx}.jpg"
        photo_map[new] = orig
        shutil.copy2(os.path.join(SRC, orig), os.path.join(DEST, new))
        print(f"{new}  <-  {orig}")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "photo_map.json"), "w", encoding="utf-8") as f:
    json.dump({"m{}_{}.jpg".format(m, i): orig for m, ids in GROUPS.items() for i, p in enumerate(ids, 1)},
              f, ensure_ascii=False, indent=2)
print("done", len(photo_map), "photos copied")
