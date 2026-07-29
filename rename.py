import argparse

import requests

from sdk import AWXDetectiveSDK
from starter import PASSWORD, USERNAME


def main() -> None:
    parser = argparse.ArgumentParser(description="Change your participant display name.")
    parser.add_argument("name", help="New display name (1-64 characters)")
    args = parser.parse_args()

    if not USERNAME or not PASSWORD:
        parser.error("set USERNAME and PASSWORD in starter.py first")

    try:
        AWXDetectiveSDK(USERNAME, PASSWORD).update_display_name(args.name)
    except (ValueError, requests.RequestException) as error:
        parser.exit(1, f"Could not change display name: {error}\n")

    print(f'Display name changed to "{args.name}".')


if __name__ == "__main__":
    main()
