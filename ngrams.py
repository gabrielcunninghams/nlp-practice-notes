from nltk import ngrams
tokens = "the quick brown fox".split()
print(list(ngrams(tokens, 2)))
