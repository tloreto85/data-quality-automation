import argparse
import json
from pathlib import Path
from .engine import run

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--scenario', choices=['target','invalid'], default='target')
    parser.add_argument('--backend', choices=['duckdb','sqlite'], default='duckdb')
    parser.add_argument('--output', type=Path, default=Path('reports/quality.json'))
    args = parser.parse_args()
    results = run(args.scenario, args.backend)
    passed = all(r['passed'] for r in results)
    report = {'backend':args.backend,'scenario':args.scenario,'passed':passed,'rules':results}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))
    return 0 if passed else 1

if __name__ == '__main__':
    raise SystemExit(main())
