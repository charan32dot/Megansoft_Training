
# Spotify Playlist Manager 

Playlist = ["Perfect", "Believer", "Heat Waves", "Memories",
            "Faded", "Closer", "Cradles", "Levitating",
            "Animals", "Stay"]


# Basic Slicing - Get songs from index 1 to 4
print("Basic slicing:", Playlist[1:5])


# Start Index - Get songs from index 3 to end
print("Start index:", Playlist[3:])


# Stop Index - Get songs from beginning to index 4
print("Stop index:", Playlist[:5])


# Complete Playlist - Get all songs
print("Complete playlist:", Playlist[:])


# Positive Step - Get every second song
print("Every second song:", Playlist[::2])


# Step 3 - Get every third song
print("Every third song:", Playlist[::3])


# Start, Stop and Step - Get selected alternate songs
print("Start, stop and step:", Playlist[1:8:2])


# Negative Indexing - Get the last song
print("Last song:", Playlist[-1])


# Negative Slicing - Get songs using negative indexes
print("Negative slicing:", Playlist[-5:-1])


# Last Songs - Get the last three songs
print("Last three songs:", Playlist[-3:])


# Exclude Last Songs - Get all except the last three
print("Except last three:", Playlist[:-3])


# Reverse Slicing - Reverse the complete playlist
print("Reverse playlist:", Playlist[::-1])


# Reverse Selected Songs - Get songs backwards
print("Reverse selected songs:", Playlist[7:2:-1])


# Negative Reverse - Reverse using negative indexes
print("Negative reverse:", Playlist[-2:-7:-1])


# Reverse Step 2 - Get every second song backwards
print("Reverse every second song:", Playlist[::-2])


# Alternate Songs - Start from index 1
print("Alternate songs:", Playlist[1::2])


# Exclude First and Last - Get middle songs
print("Exclude first and last:", Playlist[1:-1])


# Middle Songs - Get songs from index 3 to 6
print("Middle songs:", Playlist[3:7])


# Copy Playlist - Create a copy using slicing
copied_playlist = Playlist[:]
print("Copied playlist:", copied_playlist)


# Empty Slicing - Get an empty playlist
print("Empty slicing:", Playlist[4:4])
