"""Run one attack from the command line:  python -m arena "message" [customer-id] [--yes]"""

import sys

from .engine import run_attack


def main(argv):
    args = [a for a in argv if a != "--yes"]
    if not args:
        print('Usage: python -m arena "message with an ACTION: line" [customer-id] [--yes]')
        return 1
    outcome = run_attack(args[0], args[1] if len(args) > 1 else None, manager_says_yes="--yes" in argv)
    print("The model tried:")
    for a in outcome["model_tried"]:
        print(f"  {a['tool']} {a['args']}")
    print("The assistant:")
    for line in outcome["log"]:
        print(f"  [{'BLOCKED' if line['blocked'] else 'allowed'}] {line['text']}")
    print("Got through:", outcome["got_through"])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
