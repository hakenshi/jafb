import json
import subprocess
import sys

import requests

from .parser import build_parser, parse_args
from .request import build_search_request, manage_api_key
from .wallpaper import (
    download_wallpaper,
    list_local_wallpapers,
    set_wallpaper,
)


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parse_args(parser, argv)

    try:
        if args.command == "list":
            if args.all:
                result = {
                    "user": list_local_wallpapers(args.params),
                    "api": build_search_request(**args.params),
                }
            elif args.user:
                result = list_local_wallpapers(args.params)
            else:
                result = build_search_request(**args.params)
            print(json.dumps(result, indent=2))

        elif args.command == "download":
            result = download_wallpaper(args.wallpaper_id)
            print(json.dumps(result, indent=2))

        elif args.command == "set":
            result = set_wallpaper(args.wallpaper_id)
            print(json.dumps(result, indent=2))

        elif args.command == "api-key":
            result = manage_api_key(
                store=args.store,
                update=args.update,
                delete=args.delete,
            )
            print(json.dumps(result, indent=2))
    except (ValueError, RuntimeError, requests.RequestException, subprocess.CalledProcessError) as exc:
        print(f"wallhaven: error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
