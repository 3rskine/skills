import sys,re,json,collections,zipfile
from xml.etree import ElementTree as E
def read(file):
    with zipfile.ZipFile(file) as z:
        parts=[E.fromstring(z.read(p)) for p in z.namelist() if re.fullmatch(r'word/(document|footnotes|endnotes|header[0-9]+|footer[0-9]+)\.xml',p)]
        text=' '.join(''.join(t.text or '' for t in par.iter() if t.tag.endswith('}t')) for root in parts for par in root.findall('.//{*}p'))
        links=[e.get('Target','') for e in E.fromstring(z.read('word/_rels/document.xml.rels')) if e.get('TargetMode')=='External']
        clauses=collections.Counter(re.sub(r"\s+","",x) for x in re.split("[，。！？；]",text) if x.strip())
        return clauses,collections.Counter(re.findall(r'[<>≤≥±−+-]?\d[\d,]*(?:\.\d+)?(?:%|[a-zA-Z]+)?|不得|除非|僅限|未驗證|不適用',text)+links)
(x,a),(y,b)=map(read,sys.argv[1:3])
print(json.dumps(dict(removed=a-b,added=b-a,removed_clauses=x-y,added_clauses=y-x),ensure_ascii=False))
