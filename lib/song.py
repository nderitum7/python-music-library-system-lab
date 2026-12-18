
class Song:
    """Represent a song and maintain music library statistics."""

    # Shared class attributes
    count = 0
    genres = []
    artists = []
    genre_count = {}
    artist_count = {}
    artists_count = artist_count

    def __init__(self, name, artist, genre):
        self.name = name
        self.artist = artist
        self.genre = genre

        # Update shared statistics whenever a song is created
        self.add_song_to_count()
        self.add_to_genres(self.genre)
        self.add_to_artists(self.artist)
        self.add_to_genre_count(self.genre)
        self.add_to_artists_count(self.artist)

    @classmethod
    def add_song_to_count(cls):
        """Increment the total number of songs."""
        cls.count += 1

    @classmethod
    def add_to_genres(cls, genre):
        """Store each genre only once."""
        if genre not in cls.genres:
            cls.genres.append(genre)

    @classmethod
    def add_to_artists(cls, artist):
        """Store each artist only once."""
        if artist not in cls.artists:
            cls.artists.append(artist)

    @classmethod
    def add_to_genre_count(cls, genre):
        """Count songs belonging to each genre."""
        if genre not in cls.genre_count:
            cls.genre_count[genre] = 1
        else:
            cls.genre_count[genre] += 1

    @classmethod
    def add_to_artists_count(cls, artist):
        """Count songs belonging to each artist."""
        if artist not in cls.artist_count:
            cls.artist_count[artist] = 1
        else:
            cls.artist_count[artist] += 1

        # Keep the plural assignment name synchronized.
        if cls.artists_count is not cls.artist_count:
            if artist not in cls.artists_count:
                cls.artists_count[artist] = 1
            else:
                cls.artists_count[artist] += 1
