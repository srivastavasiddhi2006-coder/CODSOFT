# Dummy database using dictionaries (Movie: Genres)
movies_db = {
    "Inception": ["Sci-Fi", "Thriller", "Action"],
    "The Dark Knight": ["Action", "Crime", "Drama"],
    "Interstellar": ["Sci-Fi", "Drama", "Adventure"],
    "The Hangover": ["Comedy"],
    "Superbad": ["Comedy"],
    "Conjuring": ["Horror", "Thriller"],
    "Get Out": ["Horror", "Mystery"],
    "Pulp Fiction": ["Crime", "Drama"]
}

def recommend_movies(liked_movie):
    if liked_movie not in movies_db:
        return "Sorry, this movie is not in our database to find matches."
        
    target_genres = set(movies_db[liked_movie])
    recommendations = []
    
    for movie, genres in movies_db.items():
        if movie == liked_movie:
            continue
            
        # Count overlapping genres between movies
        common_genres = target_genres.intersection(set(genres))
        score = len(common_genres)
        
        if score > 0:
            recommendations.append((movie, score))
            
    # Sort recommendations based on highest score match
    recommendations.sort(key=lambda x: x[1], reverse=True)
    
    return [movie[0] for movie in recommendations]

def main():
    print("Available Movies in System:")
    print(", ".join(movies_db.keys()))
    print("-" * 40)
    
    user_choice = input("Enter a movie name you like from above: ").strip()
    
    # Handle simple case-insensitivity check
    matched_key = None
    for key in movies_db.keys():
        if key.lower() == user_choice.lower():
            matched_key = key
            break
            
    if matched_key:
        recs = recommend_movies(matched_key)
        if recs:
            print(f"\nBecause you liked '{matched_key}', you might also like:")
            for idx, movie in enumerate(recs, 1):
                print(f"{idx}. {movie}")
        else:
            print("\nNo direct recommendations found for this genre mix.")
    else:
        print("\nMovie not found. Please check spelling and try again.")

if __name__ == "__main__":
    main()