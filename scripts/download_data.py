from pathlib import Path
from urllib.request import urlretrieve
from zipfile import ZipFile
import tempfile
URL = "https://archive.ics.uci.edu/static/public/502/online+retail+ii.zip"
DEST = Path(__file__).resolve().parents[1] / "data" / "raw"
DEST.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory() as tmp:
    archive = Path(tmp) / "retail.zip"
    print("Downloading UCI Online Retail II (about 22 MB compressed)...")
    urlretrieve(URL, archive)
    with ZipFile(archive) as zf:
        for member in zf.namelist():
            if member.lower().endswith((".xlsx", ".csv")):
                target = DEST / Path(member).name
                with zf.open(member) as src, target.open("wb") as dst:
                    dst.write(src.read())
                print(f"Extracted {target}")
if not list(DEST.glob("*.xlsx")) and not list(DEST.glob("*.csv")):
    raise FileNotFoundError("UCI archive did not contain the expected Excel/CSV file")
