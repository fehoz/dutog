"""dutog: compact sql utility for lock wait (python)"""
import sys

def run(args: list[str]) -> int:
    print("dutog: lock-wait ok", len(args))
    return 0

if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
