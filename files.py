import json
import glob
import os
from os import path

def get_adv_file(world_path: str) -> str | None:
    adv_path = path.join(world_path, "advancements")

    for s in os.listdir(adv_path):
        if s.endswith(".json"):
            return path.join(adv_path, s)
    return None

def get_datapacks(world_path: str) -> list[str]:
    dp_path = path.join(world_path, "datapacks")

    return [path.join(dp_path, i) for i in os.listdir(dp_path)]

def get_all_advancements(datapack_path: str) -> list[str]:
    l = glob.glob("data/*/advancement/**/*.json", recursive=True, root_dir=datapack_path)
    return [path.join(datapack_path, i) for i in l]

def read_json(path: str):
    try:
        with open(path, "r") as f:
            j = json.load(f)

        return (path, j)
    except Exception as e:
        print(f"Error decoding file {path}:")
        print(e)
        return (path, {})
