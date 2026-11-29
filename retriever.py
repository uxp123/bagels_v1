from sentence_transformers import SentenceTransformer
import chromadb
import os

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["TRANSFORMERS_VERBOSITY"] = "error"

model = SentenceTransformer('all-MiniLM-L6-v2')  

def retrieve_chunks(query, ticker, n_results=3):
    client = chromadb.PersistentClient(path="chroma_db")
    collection = client.get_collection(name=ticker)
    
    query_embedding = model.encode(query).tolist()
    
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results
    )
    
    return results['documents'][0]
    

if __name__ == "__main__":
    chunks = retrieve_chunks("what are Apple's revenue segments?", "AAPL")
    
    for i, chunk in enumerate(chunks):
        print(f"\n--- Chunk {i+1} ---")
        print(chunk[:500])