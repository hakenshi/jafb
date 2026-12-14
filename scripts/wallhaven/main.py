import argparse
import json
from typing import Any, NoReturn

from .request import build_request

# import os
#
#
# def create_wallpaper_dir():
#     # Checks if the wallpaper direcotry exists, if it doenst, then, the tool must create it.
#     wallpaper_path = f"{os.getenv('HOME')}/quickshell/.wallpapers"
#     if not os.path.isdir(wallpaper_path):
#         os.mkdir(wallpaper_path)
#
#

PURITY_MAP: dict[str, str] = {
    "all": "111",
    "sfw": "100",
    "sketchy": "010",
    "nsfw": "001",
    "none": "000",
}
CATEGORY_MAP: dict[str, str] = {
    "all": "111",
    "general": "100",
    "anime": "010",
    "people": "001",
    "none": "000",
}
SORTING_CHOICES: tuple[str, ...] = (
    "date_added",
    "relevance",
    "random",
    "views",
    "favorites",
    "toplist",
)
TOP_RANGE_CHOICES: tuple[str, ...] = ("1d", "3d", "1w", "1M", "3M", "6M", "1y")

default_params: dict[str, Any] = {
    "purity": "100",
    "order": "asc",
    "categories": "101",
    "sorting": "date_added",
    "atleast": "1920x1080",
    "resolutions": "1920x1080,1920x1200",
    "ratios": "16x9,16x10",
    "page": 1,
}


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="wallhaven",
        description="Useless implementation of a wallhaven cli api for a even more useless task bar. definetly not a status bar.",
    )

    sub_parser = parser.add_subparsers(dest="command", title="commands")

    list_parser = sub_parser.add_parser(
        "list",
        help="List wallpapers from Wallhaven, local storage, or both.",
        description="List wallpapers from the Wallhaven API, the local wallpaper directory, or both.",
    )

    source_group = list_parser.add_mutually_exclusive_group()

    source_group.add_argument(
        "--api",
        action="store_true",
        help="Fetch wallpapers from the Wallhaven API using default or provided filters.",
    )
    source_group.add_argument(
        "--user",
        action="store_true",
        help="List wallpapers previously downloaded to the local wallpaper directory.",
    )
    source_group.add_argument(
        "--all",
        action="store_true",
        help='Return both local and API wallpapers as a JSON object ({"user": [...], "api": [...]}).',
    )

    filter_group = list_parser.add_argument_group("filter options")

    filter_group.add_argument(
        "-q",
        "--query",
        default=None,
        metavar="QUERY",
        help=(
            "Search query supporting Wallhaven operators: tag, -tag, +tag1 +tag2, "
            "+tag1 -tag2, @username, id:123 (standalone), type:{png|jpg}, like:<id>."
        ),
    )
    filter_group.add_argument(
        "--purity",
        default=default_params["purity"],
        metavar="PURITY",
        help="Filter by purity bitmask or name: 111/all, 100/sfw, 010/sketchy, 001/nsfw, 000/none (default: %(default)s).",
    )
    filter_group.add_argument(
        "--category",
        default=default_params["categories"],
        metavar="CATEGORY",
        help="Filter by category bitmask or name: 111/all, 100/general, 010/anime, 001/people, 000/none (default: %(default)s).",
    )
    filter_group.add_argument(
        "--sorting",
        choices=SORTING_CHOICES,
        default=default_params["sorting"],
        help="Method of sorting results (default: %(default)s).",
    )
    filter_group.add_argument(
        "--order",
        choices=["asc", "desc"],
        default=default_params["order"],
        help="Sort order for results (default: %(default)s).",
    )
    filter_group.add_argument(
        "--top-range",
        choices=TOP_RANGE_CHOICES,
        default=None,
        help="Time range for toplist sorting (only valid with --sorting toplist).",
    )
    filter_group.add_argument(
        "--at-least",
        default=default_params["atleast"],
        metavar="WxH",
        help="Minimum wallpaper resolution, e.g. 1920x1080 (default: %(default)s).",
    )
    filter_group.add_argument(
        "--resolutions",
        default=default_params["resolutions"],
        metavar="WxH,...",
        help="Comma-separated list of exact resolutions, e.g. 1920x1080,1920x1200 (default: %(default)s).",
    )
    filter_group.add_argument(
        "--ratios",
        default=default_params["ratios"],
        metavar="RATIO,...",
        help="Comma-separated list of aspect ratios, e.g. 16x9,16x10, landscape, portrait (default: %(default)s).",
    )
    filter_group.add_argument(
        "--colors",
        default=None,
        metavar="HEX",
        help="Filter by dominant 6-digit hex color without '#', e.g. 660000.",
    )
    filter_group.add_argument(
        "--page",
        type=int,
        default=default_params["page"],
        metavar="N",
        help="Result page number to fetch (default: %(default)s).",
    )
    filter_group.add_argument(
        "--seed",
        default=None,
        metavar="SEED",
        help="6-character alphanumeric seed for paginating --sorting random results.",
    )

    download_parser = sub_parser.add_parser(
        "download",
        help="Download a wallpaper by ID to the local wallpaper directory.",
        description="Download the specified wallpaper from Wallhaven and save it to the local wallpaper directory.",
    )
    download_parser.add_argument(
        "wallpaper_id",
        help="Wallhaven ID of the wallpaper to download.",
    )

    set_parser = sub_parser.add_parser(
        "set",
        help="Apply a wallpaper and update the shell theme with pywal.",
        description="Apply the specified wallpaper to the shell and generate/apply a matching theme with pywal.",
    )
    set_parser.add_argument(
        "wallpaper_id",
        help="ID of the wallpaper to apply.",
    )

    api_key_parser = sub_parser.add_parser(
        "api-key",
        aliases=["apiKey"],
        help="Manage the Wallhaven API key.",
        description="Store, update, or delete the stored Wallhaven API key.",
    )
    api_key_group = api_key_parser.add_mutually_exclusive_group(required=True)
    api_key_group.add_argument(
        "--store",
        metavar="KEY",
        help="Store a new Wallhaven API key.",
    )
    api_key_group.add_argument(
        "--update",
        metavar="KEY",
        help="Update the stored Wallhaven API key.",
    )
    api_key_group.add_argument(
        "--delete",
        action="store_true",
        help="Delete the stored Wallhaven API key.",
    )

    return parser


def parser_exit(
    parser: argparse.ArgumentParser,
    message: str | None = None,
    status: int = 0,
) -> NoReturn:
    if message:
        parser.exit(status or 2, f"{parser.prog}: error: {message}\n")
    parser.print_help()
    parser.exit(status)


def parse_args(
    parser: argparse.ArgumentParser,
    argv: list[str] | None = None,
) -> argparse.Namespace:
    args = parser.parse_args(argv)

    if not args.command:
        parser_exit(parser)

    if args.command == "apiKey":
        args.command = "api-key"

    if args.command == "list":
        raw_params: dict[str, Any] = {
            "q": args.query,
            "categories": CATEGORY_MAP.get(args.category, args.category),
            "purity": PURITY_MAP.get(args.purity, args.purity),
            "sorting": args.sorting,
            "order": args.order,
            "topRange": args.top_range,
            "atleast": args.at_least,
            "resolutions": args.resolutions,
            "ratios": args.ratios,
            "colors": args.colors.lstrip("#") if args.colors else None,
            "page": args.page,
            "seed": args.seed,
        }
        args.params = {k: v for k, v in raw_params.items() if v is not None}

    return args


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parse_args(parser, argv)

    if args.command == "list":
        if args.api or (not args.user and not args.all):
            wallpapers = build_request(**args.params)
            print(json.dumps(wallpapers, indent=2))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
