from flask import Flask, render_template, request
import pickle
import pandas as pd

app = Flask(__name__)

# ✅ Correct file loading
movies = pd.read_pickle('movies.pkl')
similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(movie_name):
    movie_name = movie_name.lower().strip()

    # Make sure column 'title' exists and is in the right format
    if 'title' not in movies.columns:
        print("Column 'title' not found in movies DataFrame.")
        return []

    movie_titles_lower = movies['title'].str.lower().str.strip()

    # Check if movie exists
    if movie_name not in movie_titles_lower.values:
        print(f"Movie '{movie_name}' not found.")
        return []

    try:
        idx = movie_titles_lower[movie_titles_lower == movie_name].index[0]
        distances = list(enumerate(similarity[idx]))
        top_movies = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]
        recommendations = movies.iloc[[i[0] for i in top_movies]]['title'].tolist()
        return recommendations
    except Exception as e:
        print("Error in recommend():", e)
        return []

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        movie_name = request.form.get('movie')
        recommendations = recommend(movie_name)
        return render_template('index.html', recommendations=recommendations, selected_movie=movie_name)
    return render_template('index.html', recommendations=None)

if __name__ == '__main__':
    app.run(debug=True)
