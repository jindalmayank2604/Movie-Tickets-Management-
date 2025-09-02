import os
import datetime
from colorama import init, Fore, Style
init(autoreset=True)

# Global Variables 
movieListPath = "D:/learning python/Projects/Movie Tickets Management/movies.txt"
ticketListPath = "D:/learning python/Projects/Movie Tickets Management/tickets.txt"

def showMovies():
    try: 
        print("🎬 Available Movies: ")
        with open(movieListPath, "r") as f:
            f.seek(0)
            moviesList = [line.strip().split(",") for line in f.readlines()]
        for movie in moviesList:
            print(f"🎬 {movie[0]} | Showtime: {movie[1]} | Seats: {movie[2]}")

    except FileNotFoundError:
        print("No files fount!")

def bookTickets():
    try: 
        # Taking input 
        name = input("Enter your full name: ")
        movie = input("Which movie?: ").strip().lower()
        showtime = input("Showtime?: ").strip().lower()
        ticketCount = int(input("How many tickets!: "))

        # Reading and Checking the availability 
        with open(movieListPath, "r") as f:
            f.seek(0)
            moviesList = [line.strip().split(",") for line in f.readlines()]

        found = False

        for m in moviesList:
            movName = m[0].strip().lower()
            movTime = m[1].strip().lower()
            seats = int(m[2].strip())

            if showtime.strip().lower() == movTime and movie.lower() == movName:
                found = True
                if ticketCount <= seats:
                    bookingDate = datetime.date.today().strftime("%Y-%m-%d") 
                    with open(ticketListPath, 'a') as f:
                        f.write(f"{name}, {movie}, {showtime}, {ticketCount}, {bookingDate}\n")
                    print(Fore.GREEN + f"Show booking for {movie.upper()} successfull!")
                    
                    seats -= ticketCount
                    m[2] = str(seats)

                    # Update file after loop
                    break
                else:
                    print(Fore.RED + f"Not enough seats! Available: {seats}")
                    found = True
                    break

        # Write updated seats after loop
        if found:
            with open(movieListPath, 'w') as f:
                for movieLine in moviesList:
                    f.write(",".join(movieLine) + "\n")
        else:
            print(Fore.RED + f"Sorry no shows found for {movie.upper()} at {showtime}")

        if not found:
            print(Fore.RED + f"Sorry no shows found for {movie.upper()} at {showtime}")
    except FileNotFoundError:
        return

def menu():
    while True:
        
        print(Fore.CYAN + "\n===== Movie Booking Menu =====")
        print(Fore.YELLOW + "1. Movie list")
        print(Fore.YELLOW + "2. Book tickets")
        print(Fore.YELLOW + "3. Clear screen")
        print(Fore.YELLOW + "4. Exit")

        choice = input(Fore.YELLOW + "Enter your choice: ")

        if choice == "1":
            showMovies()
        elif choice == "2":
            bookTickets()
        elif choice == "3":
             os.system('cls' if os.name == 'nt' else 'clear')
        elif choice == "4":
            print("Exiting... Thanks for choosing our system!")
            break
        else:
            print(Fore.RED+"Invalid choice! Try again.")

menu()       
        


 
        
    