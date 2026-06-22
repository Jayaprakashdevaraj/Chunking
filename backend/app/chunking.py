def chunk_texts(texts, chunk_size=500):
    # naive chunking by characters
    chunks = []
    for t in texts:
        for i in range(0, len(t), chunk_size):
            chunks.append(t[i:i+chunk_size])
    return chunks
