import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "src"))
import pandas as pd
from funnel import classify, in_scope

# Synthetic firms (no real data)
firms = pd.DataFrame({
    "name": ["Studio A SpA", "Pixel Games Ltda", "Films Polarizados X", "TV Repair Y", "Bakery Z", "Animacion Sur SAS"],
    "isic": ["591100", "620100", "4530", "9521", "1071", "7310"],
})

def test_routes():
    r = classify(firms)["route"].tolist()
    assert r == ["direct", "rescued", "purged", "purged", None, "rescued"]

def test_in_scope():
    assert len(in_scope(firms)) == 3

def test_generic_software_dropped():
    it = pd.DataFrame({"name": ["Consultora TI SpA"], "isic": ["620100"]})
    assert classify(it)["route"].tolist() == [None]
