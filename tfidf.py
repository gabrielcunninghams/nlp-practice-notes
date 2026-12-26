from sklearn.feature_extraction.text import TfidfVectorizer
vec = TfidfVectorizer()
X = vec.fit_transform(["I love NLP", "NLP is fun"])
print(vec.get_feature_names_out())
