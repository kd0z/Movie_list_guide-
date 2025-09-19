# Kogee Dozier
# CIS261
# Movie Guide Part 1

def display_menu():
    """
    Function to display the heading and menu choices
    """
    print("The Movie List program")
    print()
    print("COMMAND MENU")
    print("list - List all movies")
    print("add  - Add a movie")
    print("del  - Delete a movie")
    print("exit - Exit program")
    print()


def create_movie_list():
    """
    Function to prepopulate a list with movie titles
    Minimum of three titles must be in the original list
    """
    return ["The Godfather", "Inception", "The Matrix"]


def display_movies(movie_list):
    """
    Function to display all titles in the list
    """
    for i, movie in enumerate(movie_list, start=1):
        print(f"{i}. {movie}")
    print()


def add_movie(movie_list):
    """
    Function to add a title to the list
    """
    movie = input("Name: ")
    movie_list.append(movie)
    print(f"{movie} was added.\n")
    display_movies(movie_list)


def delete_movie(movie_list):
    """
    Function to delete a title from the list
    """
    try:
        number = int(input("Number: "))
        if 1 <= number <= len(movie_list):
            removed = movie_list.pop(number - 1)
            print(f"{removed} was deleted.\n")
            display_movies(movie_list)
        else:
            print("Invalid movie number.\n")
    except ValueError:
        print("Invalid input. Please enter a number.\n")


def main():
    """
    Main program function
    """
    display_menu()
    movies = create_movie_list()

    while True:
        command = input("Command: ").lower()
        if command == "list":
            display_movies(movies)
        elif command == "add":
            add_movie(movies)
        elif command == "del":
            delete_movie(movies)
        elif command == "exit":
            print("Bye!")
            break
        else:
            print("Not a valid command. Please try again.\n")


if __name__ == "__main__":
    main()

