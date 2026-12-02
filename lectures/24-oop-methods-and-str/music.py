class Song:
    def __init__(self, song_title, artist, album, genre, length_in_seconds):
        self.song_title = song_title
        self.artist = artist
        self.album = album
        self.genre = genre
        self.length_in_seconds = length_in_seconds
        self.play_count = 0

    def play(self):
        self.play_count += 1

    def __str__(self):
        """
        Returns informal representation of Song object.
        :return: A string
        """
        string_representation = f"{self.song_title}, by {self.artist} ({self.album})"

        return string_representation


def main():
    new_song = Song("Maxwell's Silver Hammer", "The Beatles", "Abbey Road", "Classic Rock", 200)
    print(new_song)

    num_of_plays = 10
    for time in range(num_of_plays):
        new_song.play()

    print(new_song.play_count)


if __name__ == '__main__':
    main()
