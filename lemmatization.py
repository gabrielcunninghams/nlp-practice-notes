from nltk.stem import WordNetLemmatizer
lem = WordNetLemmatizer()
print([lem.lemmatize(w) for w in ["running", "better", "cats"]])
