"""Restore and verify the exact exported video using Python 3.8 or newer."""
from hashlib import sha256
from pathlib import Path
import tempfile
import shutil

ROOT = Path(__file__).resolve().parent
VIDEO = ROOT / "Shunga_Indo_Greek_Final.mp4"
EXPECTED = "26daa7b83235737b222d5edc6903b1dfd607a91413bd8ef4d0e5fe47bb81f2ca"


def digest(path):
    result = sha256()
    with path.open("rb") as stream:
        for data in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(data)
    return result.hexdigest()


def main():
    if VIDEO.exists():
        if digest(VIDEO) != EXPECTED:
            raise SystemExit(f"An unrelated file already exists at {VIDEO}. No changes made.")
        print(f"Already restored and verified {VIDEO}")
        return
    with tempfile.TemporaryDirectory(dir=ROOT) as folder:
        tmp = Path(folder) / VIDEO.name
        with tmp.open("xb") as output:
            for index in range(1, 29):
                part = ROOT / "master" / f"{VIDEO.name}.part{index:02d}"
                with part.open("rb") as source:
                    shutil.copyfileobj(source, output)
        if digest(tmp) != EXPECTED:
            raise SystemExit("The assembled movie failed its SHA-256 check. Check the master folder.")
        with tmp.open("rb") as source, VIDEO.open("xb") as output:
            shutil.copyfileobj(source, output)
    print(f"Verified {VIDEO}")


if __name__ == "__main__":
    main()
