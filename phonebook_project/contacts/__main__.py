from datetime import datetime

import argparse
from pathlib import Path

from db import init_database, use_database_file
from cli import cli

APP_NAME = "phonebook"

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Contact Manager CLI tool",
        epilog="Thanks for using %(prog)s! :)",
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("-i", "--init", type=Path, metavar="DIR", help="Initialize database directory", )
    group.add_argument("-p", "--path", type=Path, metavar="FILE", help="Use database file", )
    return parser

def main():
    """Main contact manager loop."""
   
    parser = build_parser()
    args = parser.parse_args()
    
    if args.init:
        return init_database(args.init)
    if args.path:
        result =  use_database_file(args.path)
        if result != 0:
            return result
        db_name = str(args.path)
        cli(db_name)
    
    parser.print_help()
    return 1


if __name__ == "__main__":
    main()
