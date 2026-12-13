from scripts.wallhaven.request import build_request, default_params


def main():
    wallpapers = build_request(**default_params)
    print(wallpapers)

if __name__ == "__main__":
    main()
