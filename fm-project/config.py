# Config values for the application
import argparse
from pathlib import Path

APP_NAME = "monitor"

# Database configuration

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="File monitoring CLI tool",
        epilog="Thanks for using %(prog)s! :)",
    )

    group = parser.add_mutually_exclusive_group()

    group.add_argument(
        "-i", 
        "--init",
        type=Path,
        metavar="DIR",
        help="Initialize database directory",
    )

    group.add_argument(
        "-p",
        "--path",
        type=Path,
        metavar="FILE",
        help="Use database file for monitoring",
    )

    return parser