"""Regression checks for the anonymized retrospective, not human comprehension."""
from pathlib import Path
import copy, hashlib, json, re
ROOT = Path(__file__).resolve().parents[1]
EVO = ROOT / "examples/evolution"
TRACE = json.loads((EVO / "rule-trace.json").read_text(encoding="utf-8"))
ASSETS = json.loads((ROOT / "docs/public-assets.json").read_text(encoding="utf-8"))["assets"]
INDEX = (EVO / "archive-index.md").read_text(encoding="utf-8")
CASEBOOK = (EVO / "casebook.md").read_text(encoding="utf-8")
SOURCE_IDS = set(re.findall(r"^\| ([AGLP]\d{2}) \|", INDEX, re.M))
count = 0
def ok(condition, label):
    global count
    assert condition, label
    count += 1
    print("PASS", label)
def validate(trace, assets):
    assert trace["version"] == "1.0.0"
    ids = [c["id"] for c in trace["cases"]]
    assert ids == [f"E{i:02d}" for i in range(1,13)]
    for c in trace["cases"]:
        for k in ("title","evidence","provenance","before","after","root_cause","rule","verification","verification_kind"):
            assert isinstance(c[k], str) and len(c[k].strip()) >= (6 if k=="verification_kind" else 8), (c["id"], k)
        assert c["before"] != c["after"]
        assert c["source_ids"] and set(c["source_ids"]) <= SOURCE_IDS
        assert set(re.findall(r"\b[AGLP]\d{2}\b",c["evidence"])) <= set(c["source_ids"])
        path = ROOT / "playbooks" / (c["playbook"]+".md")
        assert path.is_file() and f"## {c['heading']}\n" in path.read_text(encoding="utf-8")
        assert f"## {c['id']} — {c['title']}" in CASEBOOK
        assert c["rule"] in CASEBOOK and c["verification"] in CASEBOOK
        visual = EVO / "visuals" / c["visual"]
        key = visual.relative_to(ROOT).as_posix()
        assert visual.is_file() and key in assets
        assert assets[key]["sha256"] == hashlib.sha256(visual.read_bytes()).hexdigest()
        assert assets[key]["source"].startswith("Original educational schematic")
    assert len({c["visual"] for c in trace["cases"]}) == 9
validate(TRACE, ASSETS)
ok(True, "12 case records link to evidence, canonical rules and reviewed original visuals")
decks = re.findall(r"^\| [GLP]\d{2} \|[^|]+\| (\d+) \|",INDEX,re.M)
ok(len(decks)==41 and sum(map(int,decks))==595, "41 anonymous deck records and 595 physical slides")
ok(len(SOURCE_IDS)==49,"41 deck and 8 audit family locators")
ok(len(list((EVO/"visuals").glob("*.png")))==9,"nine original schematic assets")
ok(all(p.suffix in {".md",".json",".py",".png"} for p in EVO.rglob("*") if p.is_file()), "no source decks, archives or private documents in Evolution Showcase")
for label,mutator in [
    ("unknown source locator", lambda j,a: j["cases"][0].update(source_ids=["G99"])),
    ("missing before/after evidence", lambda j,a: j["cases"][0].update(before="")),
    ("nonexistent canonical heading",lambda j,a: j["cases"][0].update(heading="Imaginary heading")),
    ("unreviewed image",lambda j,a:a.pop("examples/evolution/visuals/01-function.png")),
]:
    j,a=copy.deepcopy(TRACE),copy.deepcopy(ASSETS)
    mutator(j,a)
    try: validate(j,a)
    except AssertionError: ok(True,label+" rejected")
    else: raise AssertionError(label+" unexpectedly accepted")
print(count,"evolution regression checks passed")
