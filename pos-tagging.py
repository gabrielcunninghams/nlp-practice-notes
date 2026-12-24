import nltk
nltk.download("averaged_perceptron_tagger")
print(nltk.pos_tag(nltk.word_tokenize("The quick fox")))
