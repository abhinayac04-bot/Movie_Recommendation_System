import joblib

# Load saved files
movies = joblib.load("movies.pkl")
similarity = joblib.load("similarity.pkl")


def recommend(movie_name):
    movie_name = movie_name.strip()

    if movie_name not in movies["title"].values:
        print("\nMovie not found!")
        return

    movie_index = movies[movies["title"] == movie_name].index[0]

    distances = similarity[movie_index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    print("\nRecommended Movies:\n")

    for movie in movies_list:
        print(movies.iloc[movie[0]].title)


movie = input("Enter Movie Name: ")
recommend(movie)