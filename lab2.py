
import gensim
import numpy as np
import re

word2vec = gensim.models.KeyedVectors.load_word2vec_format("cbow.txt", binary=False)

# Искомые слова -факультет и сад
# Вычисление с подобранной линейной комбинацией
dist = word2vec.most_similar(
    positive=['университет_NOUN', 'цветник_NOUN'],
    negative=['офис_NOUN'] ,
    topn=10
)

# Ближайшие слова
pat = re.compile("(.*)_NOUN")
for i in dist: 
    e = pat.match(i[0]) 
    if e is not None: 
        print(e.group(1))
