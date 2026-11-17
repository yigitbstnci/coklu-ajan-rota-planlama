"""G-018 senaryo kümesini üretir veya diskteki kümeyi denetler.

Kullanım (depo kökünden):
    python scripts/generate_scenarios.py          # scenarios/generated/ altına yazar
    python scripts/generate_scenarios.py --check  # yazmadan bayt bayt karşılaştırır
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mapf.generation import GENERATOR_VERSION, check_suite, write_suite  # noqa: E402
from mapf.generation.generator import DEFAULT_OUTPUT_DIR  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="dosya yazmadan yeniden üretimle karşılaştır")
    args = parser.parse_args(argv)

    if args.check:
        problems = check_suite(REPO_ROOT, DEFAULT_OUTPUT_DIR)
        if problems:
            print(f"Üretici {GENERATOR_VERSION}: {len(problems)} fark bulundu")
            for p in problems:
                print(f"  {p}")
            return 1
        print(f"Üretici {GENERATOR_VERSION}: {DEFAULT_OUTPUT_DIR} yeniden üretimle bayt bayt aynı")
        return 0

    files = write_suite(REPO_ROOT, DEFAULT_OUTPUT_DIR)
    print(f"Üretici {GENERATOR_VERSION}: {len(files) - 1} senaryo ve manifest {DEFAULT_OUTPUT_DIR} altına yazıldı")
    return 0


if __name__ == "__main__":
    sys.exit(main())
