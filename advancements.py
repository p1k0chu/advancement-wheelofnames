from collections.abc import Iterable
import json

def get_completed_advs(adv_file_paths: list[str]) -> Iterable[str]:
    completed: set[str] = set()

    for adv_file_path in adv_file_paths:
        with open(adv_file_path, "r") as f:
            j: dict = json.load(f)

        for key,value in j.items():
            if type(value) != dict:
                continue

            if value["done"] == True:
                completed.add(key)
    return completed

def remove_completed(l: dict, adv_file_path: str) -> None:
    keys = list(l.keys())
    for i in get_completed_advs([adv_file_path]):
        namespace, path = i.split(":", 1)
        fp = f"data/{namespace}/advancement/{path}.json"

        for j in keys:
            if j.endswith(fp):
                l.pop(j)
