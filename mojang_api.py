from typing import Any
import requests
import urllib.parse
import json

def profile_lookup(uuid: str) -> dict[str, Any] | None:
    r = requests.get("https://api.minecraftservices.com/minecraft/profile/lookup/" + urllib.parse.quote_plus(uuid))
    if not r.ok:
        print("Couldn't query player's name using mojang api:", uuid)
        return None
    return json.loads(r.text)

def get_player_name(uuid: str) -> str:
    profile = profile_lookup(uuid)
    if profile is None or "name" not in profile:
        return uuid
    return profile["name"]

def get_name_cached(cache: dict[str, str], uuid: str) -> str:
    if not uuid in cache:
        cache[uuid] = get_player_name(uuid)
    return cache[uuid]
