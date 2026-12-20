def make_album(artist_name, album_title,number_of_songs = None):
    """Builds a dictionary describing a music album"""
    if number_of_songs:
        description = {'Name_of_artist' : artist_name.title(), 'Album_title' : album_title.title(), 'Number of songs' : number_of_songs,}
    else:
        description = {'Name_of_artist' : artist_name.title(), 'Album_title' : album_title.title(),}
    return description
print(make_album('zero','awakening'))
print()
print(make_album('tame impala', 'currents', 20))
print()
print(make_album('Dee','struggle'))

