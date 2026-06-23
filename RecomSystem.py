import pandas as pd

# Movie dataset
movies = {
    'title': [
        'Avatar',
        'Titanic',
        'The Avengers',
        'Iron Man',
        'Interstellar',
        'Inception',
        'The Dark Knight',
        'Joker',
        'Notebook',
        'La La Land'
    ],
    'genre': [
        'action sci-fi adventure',
        'romance drama',
        'action superhero',
        'action superhero tech',
        'sci-fi space drama',
        'sci-fi thriller',
        'action crime superhero',
        'crime drama thriller',
        'romance drama',
        'romance musical'
    ]
}

df = pd.DataFrame(movies)

# Recommendation function based on genre
def recommend_by_genre(user_genre):
    user_genre = user_genre.lower()
    
    # Filter movies that contain the genre keyword
    results = df[df['genre'].str.contains(user_genre)]
    
    if results.empty:
        print("\n No movies found for this genre!")
    else:
        print(f"Movies recommended for genre '{user_genre}':\n")
        for i, row in results.iterrows():
            print("->", row['title'])

# Run system
print("Genre-Based Movie Recommendation System")
print("Available genres: 1. action, 2. romance, 3. sci-fi, 4. drama, 5. thriller, 6. crime, 7. superhero, 8. musical")

user_input = input("\nEnter a genre: ")
recommend_by_genre(user_input)