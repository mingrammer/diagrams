import argparse
import sys


def run() -> int:
    """
    Run diagrams code files in a diagrams environment.
    Args:
        paths: A list of paths to Python files containing diagrams code.

    Returns:
        The exit code.
    """
    parser = argparse.ArgumentParser(
        description="Run diagrams code files in a diagrams environment.",
    )
    parser.add_argument(
        "paths",
        metavar="path",
        type=str,
        nargs="+",
        help="a Python file containing diagrams code",
    )
    args = parser.parse_args()

    for path in args.paths:
        with open(path, encoding='utf-8') as f:
            code = compile(f.read(), path, "exec")
        # Run each file like `python <path>`: in its own module-level namespace,
        # so functions it defines can see its imports.
        exec(code, {"__name__": "__main__", "__file__": path})

    return 0


def main():
    sys.exit(run())


if __name__ == "__main__":
    main()
