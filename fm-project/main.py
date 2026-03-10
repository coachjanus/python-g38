from config import build_parser
from init import init_database
from app import monitor_with_sync

def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.init:
        return init_database(args.init)

    if args.path:
        print(f"Monitoring path: {args.path}")
        monitor_with_sync(args.path)
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    SystemExit(main())
