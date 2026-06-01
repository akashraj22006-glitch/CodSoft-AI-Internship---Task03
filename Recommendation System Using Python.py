# Recommendation System Using Python
# Created by Akash Raj

# Sample movie dataset
movies = {
    "Action": [
        "Avengers",
        "Batman",
        "John Wick",
        "Mission Impossible"
    ],

    "Comedy": [
        "Mr. Bean",
        "Golmaal",
        "Hera Pheri",
        "Dhamaal"
    ],

    "Horror": [
        "Conjuring",
        "Annabelle",
        "Insidious",
        "Nun"
    ],

    "Romance": [
        "Titanic",
        "The Notebook",
        "Aashiqui 2",
        "DDLJ"
    ],

    "Sci-Fi": [
        "Interstellar",
        "Inception",
        "Avatar",
        "Matrix"
    ]
}

print("=== MOVIE RECOMMENDATION SYSTEM ===")
print()

# Show categories
print("Available Categories:")
for category in movies:
    print("-", category)

print()

# User input
choice = input("Enter your favorite category: ")

print()

# Recommendation logic
if choice in movies:
    
    print("Recommended Movies For You:")
    
    for movie in movies[choice]:
        print("✔", movie)

else:
    print("Sorry! Category not found.")