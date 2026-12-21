Playlist1 = ["Perfect","Perfect","Believer", "Heat Waves"]
Playlist2 = ["Cold","faded","closer"]

# if we want to add two playlists
Playlist =  Playlist1+Playlist2
print(Playlist)

# if we want to add new song
Playlist1.append("blinding Lights")
print(Playlist1)

# if we want to add multiple songs
Playlist1.extend(["cradles", "Levitating"])
print(Playlist1)

# if we want to add new song at specific index
Playlist1.insert(1, "Memories")
print(Playlist1)



# if we want to remove song from playlist
Playlist1.remove("Heat Waves")   
print(Playlist1)

# if we want to remove song from playlist at specific index
Playlist1.pop(1)
print(Playlist1)

# if we want to find song position in playlist
position = Playlist1.index("Perfect")
print(position)

# if we want to count how many times a song is present in playlist
count = Playlist1.count("Perfect")  
print(count)

# if we want to sort the playlist
Playlist1.sort()
print(Playlist1)

# if we want to reverse the playlist
Playlist1.reverse()  
print(Playlist1)

# if we want to clear the playlist
Playlist1.clear()
print(Playlist1)