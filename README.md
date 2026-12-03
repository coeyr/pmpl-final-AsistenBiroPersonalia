# LetterboxdCLI

Watch movies and keep your memories easily on the terminal.

## Members
- Aisyah Putri Diza (NRP: 5025251062)
- Amanda Putri Chaerunnisa (NRP: 5025251104)

## Description
LetterboxdCLI is a CLI app that runs on the terminal. Users are first shown the menu with 5 commands. Typing a number will run the corresponding command. User can first log a movie title and its genre, then add rating and comment. Newest rating and comment will replace the old ones. User can also delete one full movie log, and then view the list of stored movie logs. These logs are stored in `movies.json`.

## Feature
  1. Log Movie  : type in the movie title and genre, it will be stored with a new unique ID.
  2. Add Rating  : list of movie logs are shown, then user can type the ID of a movie that they want to give rating. To add rating, type in a number between 0.5 and 5, with multiples of 0.5. Decimals using period or comma are both accepted.
  3. Add Comment  : list of movie logs are shown, then user can type the ID of a movie that they want to give comment. To add comment, type in any letters and numbers with the limit of 50 characters.
  4. Delete Movie Log  : list of movie logs are shown, then user can type the ID of a movie that they want to delete. The full row of the movie is deleted from the list.
  5. View Movie Logs List  : list of every movie log currently stored is shown. It consists of movie title, genre, rating (if any), and comment (if any).

## How to Run
> Needs Python 3.10 or newer, no additional library required.

Open a terminal, then run:
```
python src/main.py
```
or adjusting to user environment (alternatively using `py` or `python3`)

## Example
```
[Menu shown]
Choose menu: 1
Title: Ada Apa Dengan Cinta?
Genre: Romance
Movie 1 is added: Ada Apa Dengan Cinta?
[Menu shown] 
Choose menu: 2
[Movie logs list shown] 
Movie ID: 1
Rating (0.5 to 5, multiples of 0.5): 4.5
Movie 1 rating is saved: 4.5
[Menu shown] 
Choose menu: 3
[Movie logs list shown] 
Movie ID: 1
Comment (max 50 characters): i love rangga
Movie 1 comment is saved
[Menu shown] 
Choose menu: 4
[Movie logs list shown] 
Movie ID: 1
Movie 1 is deleted
[Menu shown] 
Choose menu: 5
[Movie logs list shown] 
[Menu shown] 
Choose menu: 0
Au Revoir!
```