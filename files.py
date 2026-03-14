from collections.abc import Iterable
import json
import glob
import os
from os import path

def get_adv_files(world_path: str) -> Iterable[str]:
    adv_path = path.join(world_path, "advancements")

    return map(lambda s: path.join(adv_path, s),
               filter(lambda s: s.endswith(".json"),
                      os.listdir(adv_path)))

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
