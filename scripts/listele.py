#!/usr/bin/env python3
"""Araç listesini filtreleyen yardımcı script."""
import json, argparse, pathlib

parser = argparse.ArgumentParser(description="Araç listesi filtreleme")
parser.add_argument("--marka",  help="Marka filtresi (örn: BMW)")
parser.add_argument("--model",  help="Model filtresi (örn: M340i)")
parser.add_argument("--stage",  type=int, help="Minimum stage (1-3)")
args = parser.parse_args()

sonuclar = []
for dosya in pathlib.Path(__file__).parent.parent.glob("data/*.json"):
    with open(dosya, encoding="utf-8") as f:
        sonuclar.extend(json.load(f))

if args.marka:
    sonuclar = [x for x in sonuclar if args.marka.lower() in x["marka"].lower()]
if args.model:
    sonuclar = [x for x in sonuclar if args.model.lower() in x["model"].lower()]
if args.stage:
    sonuclar = [x for x in sonuclar if x["max_stage"] >= args.stage]

print(f"\n{len(sonuclar)} araç bulundu:\n")
for a in sonuclar:
    print(f"  {a['marka']:15} {a['model']:25} ECU: {a['ecu']:25} Yıl: {a['yil']}  Stage 1–{a['max_stage']}")
