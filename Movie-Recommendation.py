import tkinter as tk
from tkinter import ttk

movies_data = [
    {"Genre": "Horror", "Title": "The Silence of the Lambs", "Rating": 8.6, "Year": 1991, "Duration": "1h 58m",
     "Director": "Jonathan Demme", "Writers": "Thomas Harris, Ted Tally"},
    {"Genre": "Horror", "Title": "Alien", "Rating": 8.5, "Year": 1979, "Duration": "1h 57m",
     "Director": "Ridley Scott", "Writers": "Dan O'Bannon, Ronald Shusett"},
    {"Genre": "Horror", "Title": "Psycho", "Rating": 8.5, "Year": 1960, "Duration": "1h 49m",
     "Director": "Zach Cregger", "Writers": "Zach Cregger"},
    {"Genre": "Horror", "Title": "The Shining", "Rating": 8.4, "Year": 1980, "Duration": "2h 26m",
     "Director": "Stanley Kubrick", "Writers": "Stephen King, Stanley Kubrick, Diane Johnson"},
    {"Genre": "Horror", "Title": "Jaws", "Rating": 8.1, "Year": 1975, "Duration": "2h 4m",
     "Director": "Steven Spielberg", "Writers": "Peter Benchley, Carl Gottlieb"},
    {"Genre": "Horror", "Title": "The Exorcist", "Rating": 8.1, "Year": 1973, "Duration": "2h 2m",
     "Director": "Merian C. Cooper, Ernest B. Shoedsack",
     "Writers": "James Ashmore Creelman, Ruth Rose, Merian C. Cooper"},
    {"Genre": "Horror", "Title": "King Kong", "Rating": 7.9, "Year": 1933, "Duration": "1h 40m",
     "Director": "Steven Spielberg", "Writers": "Peter Benchley, Carl Gottlieb"},
    {"Genre": "Horror", "Title": "Get Out", "Rating": 7.8, "Year": 2017, "Duration": "1h 44m",
     "Director": "Jordan Peele", "Writers": "Jordan Peele"},
    {"Genre": "Horror", "Title": "Night of the Living DEad", "Rating": 7.8, "Year": 1968, "Duration": "1h 36m",
     "Director": "George A. Romero", "Writers": "John A. Russo, George A. Romero"},
    {"Genre": "Horror", "Title": "Sinners", "Rating": 7.6, "Year": 2025, "Duration": "2h 17m",
     "Director": "Ryan Coogler", "Writers": "Ryan Coogler"},
    {"Genre": "Horror", "Title": "Frankestein", "Rating": 7.5, "Year": 2025, "Duration": "0",
     "Director": "Guillermo del Toro", "Writers": "Mary Shelley, Guillermo del Toro"},
    {"Genre": "Romance", "Title": "Your Name.", "Rating": 8.4, "Year": 2016, "Duration": "1h 46m",
     "Director": "Makoto Shinkai", "Writers": "Makoto Shinkai"},
    {"Genre": "Romance", "Title": "Good Will Hunting", "Rating": 8.3, "Year": 1997, "Duration": "2h 6m",
     "Director": "Gus Van Sant", "Writers": "Matt Damon, Ben Affleck"},
    {"Genre": "Romance", "Title": "Singin’ in the Rain", "Rating": 8.3, "Year": 1952, "Duration": "1h 43m",
     "Director": "Stanley Donen, Gene Kelly", "Writers": "Betty Comden, Adolph Green"},
    {"Genre": "Romance", "Title": "The Secret in Their Eyes", "Rating": 8.2, "Year": 2009, "Duration": "2h 9m",
     "Director": "Juan José Campanella", "Writers": "Eduardo Sacheri, Juan José Campanella"},
    {"Genre": "Romance", "Title": "The Handmaiden", "Rating": 8.1, "Year": 2016, "Duration": "2h 25m",
     "Director": "Park Chan-wook", "Writers": "Chung Seo-kyung, Sarah Waters, Park Chan-wook"},
    {"Genre": "Romance", "Title": "Before Sunrise", "Rating": 8.1, "Year": 1995, "Duration": "1h 41m",
     "Director": "Richard Linklater", "Writers": "Richard Linklater, Kim Krizan"},
    {"Genre": "Romance", "Title": "Titanic", "Rating": 7.9, "Year": 1997, "Duration": "3h 14m",
     "Director": "James Cameron", "Writers": "James Cameron"},
    {"Genre": "Romance", "Title": "White Christmas", "Rating": 7.6, "Year": 1954, "Duration": "2h",
     "Director": "Michael Curtiz", "Writers": "Norman Krasna, Norman Panama, Melvin Frank"},
    {"Genre": "Romance", "Title": "Wicked", "Rating": 7.4, "Year": 2024, "Duration": "2h    40m",
     "Director": "Jon M. Chu", "Writers": "Winnie Holzman, Dana Fox, Gregory Maguire"},
    {"Genre": "Romance", "Title": "Eternity", "Rating": 7.2, "Year": 2025, "Duration": "1h 54m",
     "Director": "David Freyne", "Writers": "Patrick Dunnane, David Freyne"},
    {"Genre": "Comedy", "Title": "The Chaos Class Failed", "Rating": 8.6, "Year": 1975, "Duration": "1h 35m",
     "Director": "Ertem Egilmez", "Writers": "Sadik Sendil, Rifat ilgaz"},
    {"Genre": "Comedy", "Title": "Life is Beautiful", "Rating": 8.6, "Year": 1997, "Duration": "1h 56m",
     "Director": "Roberto Benigni", "Writers": "Vincenzo Cerami, Roberto Benigni"},
    {"Genre": "Comedy", "Title": "Back to the Future", "Rating": 8.5, "Year": 1985, "Duration": "1h 56m",
     "Director": "Robert Zemeckis", "Writers": "Robert Zemeckis, Bob Gale"},
    {"Genre": "Comedy", "Title": "City Lights", "Rating": 8.5, "Year": 1931, "Duration": "1h 27m",
     "Director": " Charles Chaplin", "Writers": "Charles Chaplin, Harry Carr, Harry Crocker"},
    {"Genre": "Comedy", "Title": "The Intouchables", "Rating": 8.5, "Year": 2011, "Duration": "1h 52m",
     "Director": "Olivier Nakache, Eric Toledano", "Writers": "Olivier Nakache, Eric toledano, Philippe Pozzo di Borgo"},
    {"Genre": "Comedy", "Title": "3 Idiots", "Rating": 8.4, "Year": 2009, "Duration": "2h 50m",
     "Director": "Rajkumar Hirani", "Writers": "Abhijat Joshi, Rajkumar Hirani, Vidhu Vinod Chopra"},
    {"Genre": "Comedy", "Title": "The Great Dictator", "Rating": 8.4, "Year": 1940, "Duration": "2h 5m",
     "Director": "Charles Chaplin", "Writers": "Charles Chaplin"},
    {"Genre": "Comedy", "Title": "Toy Story", "Rating": 8.3, "Year": 1995, "Duration": "1h 21m",
     "Director": "John Lasseter", "Writers": "John Lasseter, Pete Docter, Andrew Stanton"},
    {"Genre": "Comedy", "Title": "Up", "Rating": 8.3, "Year": 2009, "Duration": "1h 36m",
     "Director": "Pete Docter, Bob Peterson", "Writers": "Pete Docter, Bob Peterson, Tom McCarthy"},
    {"Genre": "Comedy", "Title": "The Apartment", "Rating": 8.3, "Year": 1960, "Duration": "2h 5m",
     "Director": "Billy Wilder", "Writers": "Billy Wilder, I.A.L. Diamond"},
    {"Genre": "Fantasy", "Title": "The Lord of the Rings: The Return of the King", "Rating": 9, "Year": 2003, "Duration": "3h 21m",
     "Director": "Peter Jackson", "Writers": "J.R.R. Tolkien, Fran Walsh, Philippa Boyens"},
    {"Genre": "Fantasy", "Title": "The Lord of the Rings: The Fellowship of the Ring", "Rating": 8.9, "Year": 2001, "Duration": "2h 58m",
     "Director": "Peter Jackson", "Writers": "J.R.R. Tolkien, Fran Walsh, Philippa Boyens"},
    {"Genre": "Fantasy", "Title": "The Lord of the Rings: The Two Towers", "Rating": 8.8, "Year": 2002, "Duration": "2h 59m",
     "Director": "Peter Jackson", "Writers": "J.R.R. Tolkien, Fran Walsh, Philippa Boyens"},
    {"Genre": "Fantasy", "Title": "Star Wars: Episode V -The Empire Strikes Back", "Rating": 8.7, "Year": 1980, "Duration": "2h 4m",
     "Director": "Irvin Kershner", "Writers": "Leigh Brackett, Lawrence Kasdan, George Lucas"},
    {"Genre": "Fantasy", "Title": "It's a Wonderful Life", "Rating": 8.6, "Year": 1946, "Duration": "2h 10m",
     "Director": "Frank Capra", "Writers": "Frances Goodrich, Albert Hackett, Frank Capra"},
    {"Genre": "Fantasy", "Title": "The Green Mile", "Rating": 8.6, "Year": 1999, "Duration": "3h 9m",
     "Director": "Frank Darabont", "Writers": "Stephen King, Frank Darabont"},
    {"Genre": "Fantasy", "Title": "Spirited Away", "Rating": 8.6, "Year": 2001, "Duration": "2h 4m",
     "Director": "Hayao Miyazaki", "Writers": "Hayao Miyazaki"},
    {"Genre": "Fantasy", "Title": "Your Name.", "Rating": 8.4, "Year": 2016, "Duration": "1h 46m",
     "Director": "Makoto Shinkai", "Writers": "Makoto Shinkai"},
    {"Genre": "Fantasy", "Title": "Coco", "Rating": 8.4, "Year": 2017, "Duration": "1h 45m",
     "Director": "Adrian Molina, Lee Unkrich", "Writers": "Lee Unkrich, Jason Katz, Matthew Aldrich"},
    {"Genre": "Fantasy", "Title": "Pan's Labyrinth", "Rating": 8.2, "Year": 2006, "Duration": "1h 58m",
     "Director": "Guillermo del Toro", "Writers": "Guillermo del Toro"},
    {"Genre": "Thriller","Title": "The Dark Knight","Rating": 9.1,"Year": 2008,"Duration": "2 hr 32m",
     "Director": "Christopher Nolan","Writer": "Jonathan Nolan, Christopher Nolan, David S. Goyer"},
    {"Genre": "Thriller","Title": "Inception","Rating": 8.8,"Year": 2010,"Duration": "2 hr 28 min",
     "Director": "Christopher Nolan","Writer": "Christopher Nolan"},
    {"Genre": "Thriller","Title": "Se7en","Rating": 8.6,"Year": 1995,"Duration": "2h 7m",
     "Director": "David Fincher","Writer": "Andrew Kevin Walker"},
    {"Genre": "Thriller","Title": "The Silence of the Lambs","Rating": 8.6,"Year": 1991,"Duration": "1h 58m",
     "Director": "Jonathan Demme","Writer": "Ted Tally (adapted from novel by Thomas Harris)"},
    {"Genre": "Thriller","Title": "The Dark Knight Rises","Rating": 8.4,"Year": 2012,"Duration": "2h 44m",
     "Director": "Christopher Nolan","Writer": "Jonathan Nolan, Christopher Nolan, David S. Goyer"},
    {"Genre": "Thriller","Title": "Batman Begins","Rating": 8.2,"Year": 2005,"Duration": "2h 20m",
     "Director": "Christopher Nolan","Writer": "Bob Kane, David S. Goyer, Christopher Nolan"},
    {"Genre": "Thriller","Title": "Joker","Rating": 8.3,"Year": 2019,"Duration": "2h 2m",
     "Director": "Todd Phillips","Writer": "Todd Phillips, Scott Silver, Bob Kane"},
    {"Genre": "Thriller","Title": "Shutter Island","Rating": 8.2,"Year": 2010,"Duration": "2h 18m",
     "Director": "Martin Scorsese","Writer": "Laeta Kalogridis"},
    {"Genre": "Thriller","Title": "The Prestige","Rating": 8.1,"Year": 2006,"Duration": "2h 10m",
     "Director": "Christopher Nolan","Writer": "Jonathan Nolan; Christopher Nolan (based on novel by Christopher Priest)"},
    {"Genre": "Thriller","Title": "The Departed","Rating": 8.1,"Year": 2006,"Duration": "2h 31m",
     "Director": "Martin Scorsese","Writer": "William Monahan (adapted screenplay)"},
    {"Genre": "Sci-Fi", "Title": "The Matrix", "Rating": 8.7, "Year": 1999, "Duration": "2hr 16min",
     "Director": "Lana Wachowski, Lilly Wachowski", "Writer": "Lana Wachowski, Lilly Wachowski"},
    {"Genre": "Sci-Fi", "Title": "Interstellar", "Rating": 8.7, "Year": 2014, "Duration": "2hr 49min",
     "Director": "Christopher Nolan", "Writer": "Jonathan Nolan, Christopher Nolan"},
    {"Genre": "Sci-Fi", "Title": "Avengers: Infinity War", "Rating": 8.4, "Year": 2018, "Duration": "2hr 29min",
     "Director": "Anthony Russo, Joe Russo", "Writer": "Christopher Markus, Stephen McFeely, Stan Lee, Jack Kirby, Joe Simon, Steve Englehart, Steve Gan, Bill Mantlo, Keith Giffen, Jim Starlin, Larry Lieber, Don Heck"},
    {"Genre": "Sci-Fi", "Title": "Avengers: Endgame", "Rating": 8.4, "Year": 2019, "Duration": "3hr 02min",
     "Director": "Anthony Russo, Joe Russo", "Writer": "Christopher Markus, Stephen McFeely, Stan Lee, Jack Kirby, Joe Simon, Steve Englehart, Steve Gan, Bill Mantlo, Keith Giffen, Jim Starlin, Larry Lieber, Don Heck"},
    {"Genre": "Sci-Fi", "Title": "The Avengers", "Rating": 8.0, "Year": 2012, "Duration": "2hr 23min",
     "Director": "Joss Whedon", "Writer": "Joss Whedon, Zak Penn"},
    {"Genre": "Sci-Fi", "Title": "Edge of Tomorrow", "Rating": 7.9, "Year": 2014, "Duration": "1hr 53min",
     "Director": "Doug Liman", "Writer": "Christopher McQuarrie, Jez Butterworth, John-Henry Butterworth, Hiroshi Sakurazaka"},
    {"Genre": "Sci-Fi", "Title": "Avengers: Age of Ultron", "Rating": 7.3, "Year": 2015, "Duration": "2hr 22min",
     "Director": "Joss Whedon", "Writer": "Joss Whedon, Stan Lee, Jack Kirby, Joe Simon, Jim Starlin"},
    {"Genre": "Sci-Fi", "Title": "Men in Black", "Rating": 7.3, "Year": 1997, "Duration": "1hr 38min",
     "Director": "Barry Sonnenfeld", "Writer": "Lowell Cunningham, Ed Solomon"},
    {"Genre": "Sci-Fi", "Title": "The Matrix Reloaded", "Rating": 7.2, "Year": 2003, "Duration": "2hr 18min",
     "Director": "Lana Wachowski, Lilly Wachowski", "Writer": "Lana Wachowski, Lilly Wachowski"},
    {"Genre": "Sci-Fi", "Title": "Transformers", "Rating": 7.1, "Year": 2007, "Duration": "2hr 23min",
     "Director": "Michael Bay", "Writer": "Roberto Orci, Alex Kurtzman, John Rogers"},
    {"Genre": "Action", "Title": "Inception", "Rating": 8.8, "Year": 2010, "Duration": "2hr 28min",
     "Director": "Christopher Nolan", "Writer": "Christopher Nolan"},
    {"Genre": "Action", "Title": "Die Hard", "Rating": 8.2, "Year": 1988, "Duration": "2hr 12min",
     "Director": "John McTiernan", "Writer": "Roderick Thorp, Jeb Stuart, Steven E. de Souza"},
    {"Genre": "Action", "Title": "Gladiator", "Rating": 8.2, "Year": 2005, "Duration": "2hr 35min",
     "Director": "Ridley Scott", "Writer": "David Franzoni, John Logan, William Nicholson"},
    {"Genre": "Action", "Title": "Top Gun: Maverick", "Rating": 8.2, "Year": 2022, "Duration": "2hr 11min",
     "Director": "Joseph Kosinski", "Writer": "Jim Cash, Jack Epps Jr., Peter Craig, Justin Marks, Ehren Kruger, Eric Warren Singer, Christopher McQuarrie"},
    {"Genre": "Action", "Title": "Mission: Impossible – Fallout", "Rating": 7.7, "Year": 2018,
     "Duration": "2hr 27min", "Director": "Christopher McQuarrie", "Writer": "Bruce Geller, Christopher McQuarrie"},
    {"Genre": "Action", "Title": "John Wick: Chapter 4", "Rating": 7.6, "Year": 2023, "Duration": "2hr 49min",
     "Director": "Chad Stahelski", "Writer": "Shay Hatten, Michael Finch, Derek Kolstad"},
    {"Genre": "Action", "Title": "Die Hard with a Vengeance", "Rating": 7.6, "Year": 1995, "Duration": "2hr 08min",
     "Director": "John McTiernan", "Writer": "Jonathan Hensleigh, Roderick Thorp"},
    {"Genre": "Action", "Title": "Mission: Impossible – Dead Reckoning Part 1", "Rating": 7.6, "Year": 2023, "Duration": "2hr 43min",
     "Director": "Christopher McQuarrie", "Writer": "Bruce Geller, Christopher McQuarrie, Erik Jendresen"},
    {"Genre": "Action", "Title": "John Wick", "Rating": 7.5, "Year": 2014, "Duration": "1hr 41min",
     "Director": "Chad Stahelski", "Writer": "Derek Kolstad"},
    { "Genre": "Action", "Title": "Mission: Impossible – Rogue Nation", "Rating": 7.4, "Year": 2015, "Duration": "2hr 11min",
      "Director": "Christopher McQuarrie", "Writer": "Bruce Geller, Christopher McQuarrie, Drew Pearce"},

]

root = tk.Tk()
root.title("🎬 Movie Recommendations")
root.geometry("800x600")
root.configure(bg="#1e1e2f")

title_label = tk.Label(root, text="🎥 Movie Recommendations System 🎥",
                       font=("Goudy Stout", 15, "bold"), bg="#1e1e2f", fg="#ffcc00")
title_label.pack(pady=20)

button_frame = tk.Frame(root, bg="#1e1e2f")
button_frame.pack(pady=10)

output_text = tk.Text(root, wrap="word", width=90, height=25,
                      bg="#2e2e3f", fg="#ffffff", font=("Consolas", 11))
output_text.pack(pady=10)


def display_movies():
    output_text.delete("1.0", tk.END)

    genres = {}
    for movie in movies_data:
        genres.setdefault(movie["Genre"], []).append(movie)

    for genre, group in genres.items():
        output_text.insert(tk.END, f"\n🎭 Genre: {genre}\n", "genre")
        output_text.insert(tk.END, "=" * 50 + "\n", "divider")
        for row in group:
            output_text.insert(tk.END, f" {row['Title']} ({row['Year']})\n", "title")
            output_text.insert(tk.END, f"   ⭐ Rating: {row['Rating']}\n", "rating")
            output_text.insert(tk.END, f"   ⏱ Duration: {row['Duration']}\n")
            output_text.insert(tk.END, f"   🎬 Director: {row['Director']}\n")
            output_text.insert(tk.END, f"   ✍ Writers: {row['Writers']}\n")
            output_text.insert(tk.END, "-" * 50 + "\n", "divider")

def search_by_genre():
    genre = genre_combo.get().lower()
    results = [m for m in movies_data if m["Genre"].lower() == genre]
    output_text.delete("1.0", tk.END)
    if results:
        output_text.insert(tk.END, f"\n--- Movies in Genre: {genre.title()} ---\n", "genre")
        for row in results:
            output_text.insert(tk.END, f" {row['Title']} ({row['Year']})\n", "title")
            output_text.insert(tk.END, f"   ⭐ Rating: {row['Rating']}\n", "rating")
            output_text.insert(tk.END, f"   ⏱ Duration: {row['Duration']}\n")
            output_text.insert(tk.END, f"   🎬 Director: {row['Director']}\n")
            output_text.insert(tk.END, f"   ✍ Writers: {row['Writers']}\n")
            output_text.insert(tk.END, "-" * 50 + "\n", "divider")
    else:
        output_text.insert(tk.END, "No movies found in that genre.\n", "error")

def exit_app():
    root.destroy()


view_button = tk.Button(button_frame, text="📜 View All Movies", command=display_movies,
                        font=("Goudy Stout", 8, "bold"), bg="#ff5733", fg="white", width=20)
view_button.grid(row=0, column=0, padx=10)


unique_genres = sorted(set(m["Genre"] for m in movies_data))
genre_combo = ttk.Combobox(button_frame, values=unique_genres, font=("Arial", 12))
genre_combo.grid(row=0, column=1, padx=10)

search_button = tk.Button(button_frame, text="🔍 Search by Genre", command=search_by_genre,
                          font=("Goudy Stout", 8, "bold"), bg="#33c4ff", fg="black", width=20)
search_button.grid(row=0, column=2, padx=10)

exit_button = tk.Button(button_frame, text="❌ Exit", command=exit_app,
                        font=("Goudy Stout", 8, "bold"), bg="#c70039", fg="white", width=20)
exit_button.grid(row=0, column=3, padx=10)


output_text.tag_config("genre", foreground="#ffcc00", font=("Arial", 12, "bold"))
output_text.tag_config("title", foreground="#33ff77", font=("Arial", 10, "bold"))
output_text.tag_config("rating", foreground="#ff5733", font=("Arial", 10, "bold"))
output_text.tag_config("divider", foreground="#888888")
output_text.tag_config("error", foreground="red", font=("Goudy Stout", 8, "bold"))

root.mainloop()
