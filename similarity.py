from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
vec = TfidfVectorizer()
X = vec.fit_transform(["I love cats", "Cats are great"])
print(cosine_similarity(X))
