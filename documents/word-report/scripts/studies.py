"""Load only the 16 named references bundled with this standalone install."""
import hashlib
import json
from pathlib import Path

SKILL=Path(__file__).resolve().parents[1]
ROOT=SKILL/'assets/studies'
LANGUAGES=('en','zh-TW')
KEYS=('01','02','03','04','05','06','07','draft')


def resolve(key, language):
    if key not in KEYS or language not in LANGUAGES:
        raise ValueError('Unknown study or language')
    file=ROOT/language/(key+'.png')
    catalog=ROOT/'index.json'
    if any(p.resolve()!=p or not p.is_file() for p in (file,catalog)):
        raise ValueError('Missing or redirected study. Reinstall this skill into an empty directory.')
    entry=json.loads(catalog.read_text(encoding='utf8')).get(f'{language}/{key}.png',{})
    if not entry.get('source') or hashlib.sha256(file.read_bytes()).hexdigest()!=entry.get('sha256'):
        raise ValueError(f'Changed study {language}/{key}. Reinstall the package. Do not search other directories.')
    return file


if __name__=='__main__':
    for lang in LANGUAGES:
        for key in KEYS:
            resolve(key,lang)
    print('16 packaged references verified. Inspect the actual images before use.')
