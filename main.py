import json
import sys
import os
import urllib.parse

import files
import cache
import advancements
from utils import flatmap

def main():
    if len(sys.argv) > 1:
        world_path = sys.argv[1]
    else:
        world_path = input("Enter path to your world: ")

    if len(sys.argv) > 2:
        print("Unexpected arguments", file = sys.stderr)
        exit(1)

    packs = files.get_datapacks(world_path)
    print(f"Found {len(packs)} datapacks")
    packs = cache.unzip_into_cache(packs)
    print("Extracted.")

    advfile = files.get_adv_file(world_path)

    advs = flatmap(files.get_all_advancements, packs)
    jsons = dict(map(files.read_json, advs))

    if advfile is not None:
        advancements.remove_completed(jsons, advfile)

    titles: list[dict[str, str]] = []
    for i in jsons.values():
        if "display" in i:
            title = i["display"]["title"]
            if type(title) != str:
                title = str(title["translate"])
            titles.append({"text": title})

    wheel = {
        "wheelConfig": {
            "entries": titles,
            "maxNames": 50,
            "title": "BAC",
            "slowSpin": True,
        }
    }

    wheels = {
        "wheels": [wheel]
    }

    with open("wheel.wheel", "w") as f:
        json.dump(wheels, f)

if __name__ == "__main__":
    main()
