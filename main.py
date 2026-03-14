import json
import sys
import os
from os import path

import files
import cache
import advancements
import mojang_api
from utils import flatmap

def choose_advfiles(name_cache: dict[str, str], files: list[str]) -> list[str]:
    print("Found several player's advancements, please choose one:")
    print("[0] All of them.")

    for i in range(len(files)):
        uuid = path.basename(files[i]).removesuffix(".json")
        name = mojang_api.get_name_cached(name_cache, uuid)
        print(f"[{i+1}] {name}")
    print()

    i = -1
    while i < 0 or i > len(files)+1:
        try:
            i = int(input("Your option: "))
        except ValueError:
            pass

    if i == 0:
        return files
    return list(files[i-1])

def main():
    if len(sys.argv) > 1:
        world_path = sys.argv[1]
    else:
        world_path = input("Enter path to your world: ").strip("\"'")

    if len(sys.argv) > 2:
        print("Unexpected arguments", file = sys.stderr)
        exit(1)

    if path.exists(".cache/names.json"):
        with open(".cache/names.json", "r") as f:
            names: dict[str, str] = json.load(f)
    else:
        names: dict[str, str] = {}

    packs = files.get_datapacks(world_path)
    print(f"Found {len(packs)} datapacks")
    packs = cache.unzip_into_cache(packs)
    print("Extracted.")

    advs = flatmap(files.get_all_advancements, packs)
    jsons = dict(map(files.read_json, advs))

    advfiles = list(files.get_adv_files(world_path))
    if len(advfiles) == 1:
        advancements.remove_completed(jsons, advfiles[0])
    elif len(advfiles) > 0:
        for fl in choose_advfiles(names, advfiles):
            advancements.remove_completed(jsons, fl)

    entries: list[dict[str, str]] = []
    for i in jsons.values():
        if "display" in i:
            title = i["display"]["title"]
            if type(title) != str:
                title = str(title["translate"])
            desc = i["display"]["description"]
            if type(desc) != str:
                desc = str(desc["translate"])
            entries.append({"text": title, "message": desc})

    wheel = {
        "wheelConfig": {
            "entries": entries,
            "maxNames": 50,
            "title": "BAC",
            "slowSpin": True,
            "isAdvanced": False,
        }
    }

    wheels = {
        "wheels": [wheel]
    }

    with open("wheel.wheel", "w") as f:
        json.dump(wheels, f)

    if not path.exists(".cache"):
        os.mkdir(".cache")

    with open(".cache/names.json", "w") as f:
        json.dump(names, f)

if __name__ == "__main__":
    main()
