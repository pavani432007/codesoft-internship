import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity
Sampledata = {
    'Movie': [ 'Iron Man', 'Captain America', 'Batman', 'Superman','Avengers','Thor'],
    'Genre': [ 'Action Tech','Action Superhero','Action Dark','Action Superhero','Action Superhero','Action Fantasy']
}
df = pd.DataFrame(Sampledata)
cv = CountVectorizer()
matrix = cv.fit_transform(df['Genre'])
similarity = cosine_similarity(matrix)
def recommend(movie_name):
    movie_index = df[df['Movie'] == movie_name].index[0]
    scores = list(enumerate(similarity[movie_index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    print("Recommended Movies:")
    for i in scores[1:4]:
        print(df.iloc[i[0]]['Movie'])
movie = input("Enter a movie name: ")
recommend(movie)