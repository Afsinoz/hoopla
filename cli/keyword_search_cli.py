#!/usr/bin/env python3

import argparse
import json





def main() -> None:

    with open("data/movies.json") as f:
        movies_dict = json.load(f)

    print(movies_dict.keys())



    parser = argparse.ArgumentParser(description="Keyword Search CLI")
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    search_parser = subparsers.add_parser("search", help="Search movies using BM25")
    search_parser.add_argument("query", type=str, help="Search query")

    args = parser.parse_args()

    match args.command:
        case "search":
            print("Searching for:", args.query)
            i = 1
            for  movie in movies_dict['movies']:
                if i == 6:
                    break
                if args.query in movie["title"]:
                    print(f"{i}. {movie['title']}")
                    i+=1
         
        
        case _:
            parser.print_help()


if __name__ == "__main__":
    main()
