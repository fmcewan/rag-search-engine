import argparse

from utilities import load_json_data

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            print(f"Searching for: {args.query}")

            movies_json_data = load_json_data("data/movies.json")
            movies_dict = movies_json_data["movies"]

            titles = [movie["title"] for movie in movies_dict if args.query in movie["title"]] 
            titles = titles[:5]

            count = 1
            for title in titles:
                print(f"{count}. {title}")
                count += 1

        case _:
            parser.print_help()

if __name__ == "__main__":
    main()
