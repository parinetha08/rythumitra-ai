import json
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MOD_PATH = ROOT / "modules" / "crop_recommendation.py"

spec = importlib.util.spec_from_file_location("crop_recommendation", str(MOD_PATH))
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)

def main():
    res = mod.recommend_crops("Warangal", "Kharif", "Black Soil", "Medium", "5-10 Acres")
    print(json.dumps(res, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
#!/usr/bin/env python3
import argparse
import importlib.util
import json
import os


def load_module():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    mod_path = os.path.join(repo_root, 'modules', 'crop_recommendation.py')
    spec = importlib.util.spec_from_file_location('crop_recommendation', mod_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    p = argparse.ArgumentParser(description='Run crop recommendation sample')
    p.add_argument('--district', default='Warangal')
    p.add_argument('--season', default='Kharif')
    p.add_argument('--soil', default='Black Soil')
    p.add_argument('--water', default='Medium')
    p.add_argument('--farm', '--farm_size', dest='farm', default='5-10 Acres')
    p.add_argument('--limit', type=int, default=3)
    args = p.parse_args()

    mod = load_module()
    results = mod.recommend_crops(args.district, args.season, args.soil, args.water, args.farm, limit=args.limit)
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
