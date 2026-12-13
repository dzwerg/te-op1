#!/usr/bin/env python3
"""Build and test ten DZ VL-1 approximations using your local mondo.exe.
NO DEVICE WRITES. No existing AIF files are replaced.
"""
from pathlib import Path
import subprocess
import sys
import json

HERE=Path(__file__).resolve().parent
PARENT=HERE.parent
MONDO=PARENT/'mondo.exe'
SOURCE=HERE/'json'
OUTPUT=HERE/'build'


def main():
    if not MONDO.is_file():
        print(f'FEHLER: {MONDO} fehlt. Lege DZ-VL1-BANK in deinen te-op1-Ordner.')
        return 2
    files=sorted(SOURCE.glob('DZ_VL1_*.json'))
    if len(files)!=10:
        print(f'FEHLER: Erwartet 10 JSON-Dateien, gefunden: {len(files)}')
        return 2
    OUTPUT.mkdir(exist_ok=True)
    good=0
    for src in files:
        dst=OUTPUT/(src.stem+'.aif')
        print(f'\n--- {src.stem} ---',flush=True)
        data=json.loads(src.read_text(encoding='utf-8'))
        keys=list(data)
        if keys!=sorted(keys):
            print('FEHLER: JSON-Schluessel sind nicht alphabetisch sortiert!')
            return 2
        if dst.exists():
            print('Bereits vorhanden; NICHT ueberschrieben:',dst.name)
        else:
            p=subprocess.run([str(MONDO),'build',str(src),str(dst)],cwd=PARENT,check=False)
            if p.returncode!=0:
                print('BUILD FEHLGESCHLAGEN:',src.name)
                return p.returncode or 1
        t=subprocess.run([str(MONDO),'test',str(dst)],cwd=PARENT,check=False)
        if t.returncode!=0:
            print('FORMATTEST FEHLGESCHLAGEN:',dst.name)
            return t.returncode or 1
        good+=1
    print(f'\nFERTIG: {good}/10 AIF-Presets lokal erzeugt und von mondo getestet.')
    print('Ausgabe:',OUTPUT)
    print('Kein Preset wurde auf deinen OP-1 field uebertragen.')
    return 0

if __name__=='__main__':
    sys.exit(main())
