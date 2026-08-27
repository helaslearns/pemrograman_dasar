Songlist = {}

def add_song():
    title = input("Enter the song title: ")
    artist = input("Enter the artist name: ")
    Songlist[title] = artist
    print(f"Song '{title}' by {artist} added to the list.")

def remove_song():
    title = input("Enter the song title to remove: ")
    if title in Songlist:
        del Songlist[title]
        print(f"Song '{title}' removed from the list.")
    else:
        print(f"Song '{title}' not found in the list.")

def view_songs():
    if Songlist:
        print("Current song list:")
        for title, artist in Songlist.items():
            print(f" - {title} by {artist}")
    else:
        print("The song list is empty.")

def main():
    while True:
        print("1. Add a song")
        print("2. Remove a song")
        print("3. View all songs")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == '1':
            add_song()
        elif choice == '2':
            remove_song()
        elif choice == '3':
            view_songs()
        elif choice == '4':
            break
        else:
            print("Invalid choice. Please try again.")