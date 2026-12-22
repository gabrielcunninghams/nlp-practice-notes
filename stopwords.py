from nltk.corpus import stopwords
words = ["this", "is", "a", "test"]
filtered = [w for w in words if w not in stopwords.words("english")]
print(filtered)
