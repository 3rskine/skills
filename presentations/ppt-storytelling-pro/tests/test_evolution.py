"""Regression checks for the anonymized retrospective, not human comprehension."""
from pathlib import Path
import copy, hashlib, json, re, posixpath
from zipfile import ZipFile
from xml.etree import ElementTree as ET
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
catalog = json.loads((EVO/"deck-index.json").read_text(encoding="utf-8"))
assert catalog["release_version"] == "1.0.0"
assert re.search(r"version: ['\"]?1\.0\.0", (ROOT/"SKILL.md").read_text())
assert "1.0.0" in (ROOT/"AGENTS.md").read_text()
records = {d["id"]:d for d in catalog["decks"]}
ok(len(records)==15 and sum(d["physical_slides"] for d in records.values())==242,"15 full source-derived native snapshots, 242 physical slides")
assert set(records) <= SOURCE_IDS
ok({p.relative_to(EVO).as_posix() for p in EVO.rglob("*.pptx")} == {d["path"] for d in records.values()},"only cataloged native decks published")
ok(all(p.suffix in {".md",".json",".py",".png",".pptx"} for p in EVO.rglob("*") if p.is_file()),"no raw archives or private documents")
NS_REL = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
def local(e): return e.tag.rsplit("}",1)[-1]
def deck_slides(z):
    root=ET.fromstring(z.read("ppt/presentation.xml"))
    rels={e.get("Id"): e.get("Target") for e in ET.fromstring(z.read("ppt/_rels/presentation.xml.rels"))}
    slide_list=next(e for e in root if local(e)=="sldIdLst")
    return [ET.fromstring(z.read(t.lstrip("/") if t.startswith("/") else posixpath.normpath(posixpath.join("ppt",t)))) for e in slide_list for t in [rels[e.get(NS_REL+"id")]]]
def slide_text(id,n):
    with ZipFile(EVO/records[id]["path"]) as z:
        return " ".join(e.text or "" for e in deck_slides(z)[n-1].iter() if local(e)=="t")
for d in records.values():
    p=EVO/d["path"]
    assert p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest()==d["sha256"]==ASSETS[p.relative_to(ROOT).as_posix()]["sha256"]
    with ZipFile(p) as z:
        assert z.testzip() is None
        names=set(z.namelist())
        slides=deck_slides(z)
        assert len(slides)==d["physical_slides"]
        assert sum(any(local(e)=="timing" for e in x.iter()) for x in slides)==d["timing_slides"]
        assert sum(sum(local(e) in {"sldZmObj","sectionZmObj"} for e in x.iter()) for x in slides)==d["zoom_objects"]
        assert sum(x.get("show") in ("0","false") for x in slides)==d["hidden_slides"]
        for name in names:
            if name.endswith(".rels"):
                for e in ET.fromstring(z.read(name)):
                    assert e.get("TargetMode","").lower()!="external",(d["id"],name)
                    t=e.get("Target"); parent=posixpath.dirname(posixpath.dirname(name))
                    dest=t.lstrip("/") if t.startswith("/") else posixpath.normpath(posixpath.join(parent,t))
                    assert dest in names,(d["id"],name,dest)
    ok(True,d["id"]+" native package, slide count, timing/Zoom counts, links and reviewed hash")
assert [x["id"] for x in catalog["cases"]]==[f"E{i:02d}" for i in range(1,13)]
for c in catalog["cases"]:
    assert c["before"] and c["after"] and c["comparison_kind"]
    for pointer in c["before"]+c["after"]:
        d=records[pointer["deck"]]
        pages=pointer["pages"]
        assert pages=="all" or all(1<=int(n)<=d["physical_slides"] for n in re.findall(r"\d+",pages)), (c["id"],pointer)
        assert "decks/"+d["id"]+".pptx" in CASEBOOK
ok(True,"all 12 cases map to available earlier/later native snapshots and page ranges")
ok("02 / 07" in slide_text("L08",2) and "02 / 06" in slide_text("L09",2),"deliberately broken footer remains inspectable, corrected fixture distinct")
ok("Deep view" not in slide_text("P02",8) and "Deep view" in slide_text("P03",8),"historical intermediate-return omission and repair remain distinct")
ok("表現會最好" in slide_text("G22",19) and "表現會最好" not in slide_text("G21",19),"human-supervised prediction title change remains intact")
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
