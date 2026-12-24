"""Build one text per item that describes what it is about."""


def join_name(name):
    """'Sam Worthington' -> 'samworthington' (one single word)."""
    return "".join(ch for ch in name.lower() if ch.isalnum())


def build_movie_tags(movie):
    """Combine all the descriptive columns of one movie into one text."""
    names = movie["genres"] + movie["cast"] + movie["directors"]
    parts = [movie["overview"].lower()]
    parts += [keyword.lower() for keyword in movie["keywords"]]
    parts += [join_name(name) for name in names]
    return " ".join(parts)


def add_movie_tags(movies):
    """Return a copy of the table with a new 'tags' column."""
    movies = movies.copy()
    movies["tags"] = movies.apply(build_movie_tags, axis=1)
    return movies