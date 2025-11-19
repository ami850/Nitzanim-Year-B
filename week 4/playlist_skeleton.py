liked_songs = {
    "Shake It Off": {
        "artist": "Taylor Swift",
        "duration": (3, 23),
        "genre": "Pop"
    },
    "Shemesh": {
        "artist": "Mergi",
        "duration": (2, 33),
        "genre": "Israeli"
    },
    "Chop Suey!": {
        "artist": "System of a Down",
        "duration": (3, 30),
        "genre": "Metal"
    },
    "Mimaamakim": {
        "artist": "Idan Raichel",
        "duration": (4, 33),
        "genre": "Israeli"
    },
    "Do I Wanna Know?": {
        "artist": "Arctic Monkeys",
        "duration": (4, 26),
        "genre": "Rock"
    },
    "Love Story": {
        "artist": "Taylor Swift",
        "duration": (3, 55),
        "genre": "Pop"
    },
    "Bo’ee": {
        "artist": "Idan Raichel",
        "duration": (4, 45),
        "genre": "Israeli"
    },
    "Nigmar":{
        "artist": "Idan Amedi",
        "duration": (4, 45),
        "genre": "Israeli Pop"
    },
    "Tudu Bom":{
        "artist": "Stattic and Ben el",
        "duration": (3, 43),
        "genre": "Israeli Pop"
    },
    "Attention":{
        "artist": "Charlie puth",
        "duration": (2, 43),
        "genre": "Pop"
    }

}

def song_in_liked_songs(song):
    if song in liked_songs.keys():
        print("The song is in the playlist!")
        answer = input("Do you want to remove it? ")
        if answer.lower() == "yes":
            liked_songs.pop(song)
            print("The song: " , song , " had been removed successfully!")




def main():
    song = input("What song is it? ")
    song_in_liked_songs(song)
main()


