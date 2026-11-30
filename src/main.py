"""Scaffold inspection command; experiment execution is not implemented yet."""
import argparse
import json
from dataclasses import asdict
from .config import ExperimentConfig


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show-config", action="store_true", help="Print template defaults; no API calls")
    args = parser.parse_args()
    if args.show_config:
        print(json.dumps(asdict(ExperimentConfig()), indent=2))
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
