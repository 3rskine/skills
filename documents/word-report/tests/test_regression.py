from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from check_regression import compare, scan

first = dict(page=1, size_pt=[595, 842], modal_pt=11, review=[],
             longest_gap_mm=10, bottom_free_pct=10)
last = dict(first, page=2, longest_gap_mm=18, bottom_free_pct=15, modal_pt=10,
            review=["check_small_text"])
a = dict(pages=[first])
b = dict(pages=[first, last])
r = compare(a, b, [[1, 2]])
assert r["unmatched_after"] == [1]
assert r["pages"][0]["new_checks"] == ["check_small_text", "gap_growth", "end_growth", "smaller_type"]
assert not compare(a, a, [[1, 1]])["pages"][0]["new_checks"]
try:
    compare(a, b, [[0, 1]])
except ValueError:
    pass
else:
    raise AssertionError("Invalid mapping accepted")
rules = [dict(term="NAT", source="RFC 3022", forbid=["Internet address translation"])]
assert scan(["Network address translation", "Internet address\ntranslation"], rules)[0]["page"] == 2
print("PASS moved pages, baseline, boundary values, invalid pairs and wrapped terminology")
