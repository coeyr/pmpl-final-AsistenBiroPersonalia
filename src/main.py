from movie import (add_comment, add_movie, show_table, delete_movie, give_rating)
from storage import load_movies, save_movies
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BANNER = r"""
  .---------------------------------------.
  |   ///   ///   ///   ///   ///   ///   |
  '---------------------------------------'
  .---------------------------------------.
  |                                       |
  |       L e t t e r b o x d C L I       |
  |      track and review your movies.    |
  |                                       |
  |  SCENE: 01      TAKE: 01      ROLL: 1 |
  '---------------------------------------'"""

MENU = """
───────── ℒetterboxdCLI ★ ─────────
           1. Log Movie
           2. Add Rating
           3. Add Comment
           4. Delete Movie Log
           5. View Movie Logs List
           0. Exit
─────────────────𝜗ৎ─────────────────"""

def show_result(movies, result):
    ok, message = result
    print(message)
    if ok:
        save_movies(movies)


def menu_add_movie(movies):
    title = input("Title: ").strip()
    genre = input("Genre: ").strip()
    show_result(movies, add_movie(movies, title, genre))


def menu_give_rating(movies):
    if not movies:
        print("No movie yet.")
        return
    show_table(movies)
    movie_id = input("Movie ID: ").strip()
    rating = input("Rating (0.5 to 5, multiples of 0.5): ").strip()
    show_result(movies, give_rating(movies, movie_id, rating))


def menu_add_comment(movies):
    if not movies:
        print("No movie yet.")
        return
    show_table(movies)
    movie_id = input("Movie ID: ").strip()
    comment = input("Comment (max 50 character): ").strip()
    show_result(movies, add_comment(movies, movie_id, comment))


def menu_delete_movie(movies):
    if not movies:
        print("No movie yet.")
        return
    show_table(movies)
    movie_id = input("Movie ID: ").strip()
    show_result(movies, delete_movie(movies, movie_id))


def menu_view_movies(movies):
    show_table(movies)


ACTIONS = {
    "1": menu_add_movie,
    "2": menu_give_rating,
    "3": menu_add_comment,
    "4": menu_delete_movie,
    "5": menu_view_movies,
}


def main():
    movies = load_movies()
    print(BANNER)
    while True:
        print(MENU)
        choice = input("Choose menu: ").strip()
        if choice == "0":
            print("Au Revoir!")
            break
        action = ACTIONS.get(choice)
        if action is None:
            print("Invalid menu. Choose number from 1 to 5.")
            continue
        action(movies)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nAu Revoir!")