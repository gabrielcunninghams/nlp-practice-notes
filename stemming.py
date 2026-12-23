from nltk.stem import PorterStemmer
ps = PorterStemmer()
print([ps.stem(w) for w in ["running", "runs", "runner"]])
