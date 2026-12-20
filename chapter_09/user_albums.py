def make_album(artist_name, album_title,number_of_songs = None):
    """Builds a dictionary describing a music album"""
    if number_of_songs:
        description = {'Name_of_artist' : artist_name.title(), 'Album_title' : album_title.title(), 'Number of songs' : number_of_songs,}
    else:
        description = {'Name_of_artist' : artist_name.title(), 'Album_title' : album_title.title(),}
    return description
while True:
    print("\nPress q anytime to quit")   
    artist = input('What is your artist name? ')
    artist = artist.title()
    if artist == 'Q':
        break
    title = input('What is the name of your album? ')
    title = title.title()
    if title == 'Q':
        break
    songs = input("How many songs are in the album(Optional)? ")
    songs = songs.upper()
    if songs == 'Q':
        break
    else:
        if songs != "":
            songs = int(songs)
    print()
    print(make_album(artist, title, songs))