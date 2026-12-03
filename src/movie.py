# ===== Diza's part: R1, R3 =====


# ===== Amanda's part: find_movie(), R2, R4, R5 =====
def show_table(movies):
    print()
    print(view_movies(movies))
    print()

def find_movie(movies, movie_id_text):
    text = movie_id_text.strip()
    if not (text.isascii() and text.isdigit()):
        return None, "Movie ID must be number."
    movie_id = int(text)
    for movie in movies:
        if movie["id"] == movie_id:
            return movie, None
    return None, "Movie not found!"


def give_rating(movies, movie_id_text, rating_text):
    movie, error = find_movie(movies, movie_id_text)
    if error:
        return False, error

    try:
        rating = float(rating_text.strip().replace(",", "."))
    except ValueError:
        return False, "Rating must be number."

    if not (0.5 <= rating <= 5) or not (rating * 2).is_integer():
        return False, "Rating must be between 0.5 and 5 with multiples of 0.5."

    movie["rating"] = rating
    return True, f"{movie['id']} rating is saved: {rating:.1f}"


def delete_movie(movies, movie_id_text):
    movie, error = find_movie(movies, movie_id_text)
    if error:
        return False, error

    movies.remove(movie)
    return True, f"{movie['id']} ({movie['title']}) deleted."


def view_movies(movies):
    if not movies:
        return "No movie yet."

    rows = [("ID", "Title", "Genre", "Rating", "Comment")]
    for movie in movies:
        rating = movie.get("rating")
        rating_text = "-" if rating is None else f"{rating:.1f}"
        comment_text = movie.get("comment") or "-"
        rows.append((str(movie["id"]), movie["title"], movie["genre"],
                     rating_text, comment_text))

    widths = [max(len(row[i]) for row in rows) for i in range(5)]
    lines = [" | ".join(cell.ljust(widths[i]) for i, cell in enumerate(row)).rstrip()
             for row in rows]
    lines.insert(1, "-+-".join("-" * width for width in widths))
    return "\n".join(lines)