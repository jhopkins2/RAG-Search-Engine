#!/usr/bin/env python3

import argparse
import json

def main() -> None:
    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    with open("data/movies.json", "r") as fp:
        movies_dict = json.load(fp)

    found_movies = []

    match args.command:
        case "search":
            for movie in movies_dict["movies"]:
                if args.query in movie["title"]:
                    found_movies.append(movie)

                if len(found_movies) >= 5:
                    break

            def key_sort(temp):
                return temp["id"]

            sorted_found_movies = sorted(found_movies, key=key_sort)
            for i, movie in enumerate(sorted_found_movies):
                print(f"{i+1}. {movie['title']}")
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
