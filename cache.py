import hashlib
import zipfile
from os import path
import os

# doesn't touch directories obv, returns a list of final directories
def unzip_into_cache(packs: list[str]) -> list[str]:
    if path.isfile(".cache"):
        os.remove(".cache")

    if not path.exists(".cache"):
        os.mkdir(".cache")

    for i in range(len(packs)):
        pack = packs[i]
        if path.isdir(pack):
            continue

        if not pack.endswith(".zip"):
            continue

        with open(pack, "rb") as f:
            m = hashlib.sha1(usedforsecurity=False)
            data = bytearray(1024)
            while True:
                size = f.readinto(data)
                m.update(data[:size])

                if size < 1024:
                    break
            digest = m.digest().hex()

        packs[i] = path.join(".cache", digest)
        if path.exists(packs[i]):
            continue

        with zipfile.ZipFile(pack) as zf:
            zf.extractall(packs[i])

    return packs
