def encode(word):
    vector_embedding = [0 for _ in range(256)]
    for token in word:
        vector_embedding[ord(token)] += 1
    return vector_embedding 