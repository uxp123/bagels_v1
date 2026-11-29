import os
from sentence_transformers import SentenceTransformer
import chromadb

os.environ["TOKENIZERS_PARALLELISM"] = "false"
os.environ["TRANSFORMERS_VERBOSITY"] = "error"

SECTIONS = [
    "Item 1.\xa0",
    "Item 1A.\xa0",
    "Item 1B.\xa0",
    "Item 1C.\xa0",
    "Item 2.\xa0",
    "Item 3.\xa0",
    "Item 4.\xa0",
    "Item 5.\xa0",
    "Item 6.\xa0",
    "Item 7.\xa0",
    "Item 7A.\xa0",
    "Item 8.\xa0",
    "Item 9.\xa0",
    "Item 9A.\xa0",
    "Item 9B.\xa0",
]

MAX_CHUNK_WORDS = 1500


def word_based_split(text, chunk_size=500, overlap=50):
    # original split logic — kept as a fallback
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = words[i: i + chunk_size]
        chunks.append(" ".join(chunk))
        i += chunk_size - overlap
    return chunks


def split_by_sections(text):
    chunks = []

    # to find where each section header appears in the text
    positions = []
    for section in SECTIONS:
        idx = text.find(section)
        if idx != -1:
            positions.append((idx, section))

    # to sort them by position so they're in document order
    positions.sort(key=lambda x: x[0])

    # if no headers found return empty — fallback will handle it
    if not positions:
        return []

    # to slice the text between each header
    for i, (pos, section) in enumerate(positions):
        if i + 1 < len(positions):
            next_pos = positions[i + 1][0]
            chunk = text[pos:next_pos].strip()
        else:
            #to take everything to end of document
            chunk = text[pos:].strip()

        # to skip tiny sections (less than 50 words)
        if len(chunk.split()) < 50:
            continue

        # if section is too large, split it further
        if len(chunk.split()) > MAX_CHUNK_WORDS:
            sub_chunks = word_based_split(chunk, chunk_size=MAX_CHUNK_WORDS, overlap=100)
            chunks.extend(sub_chunks)
        else:
            chunks.append(chunk)

    return chunks


def split_into_chunks(text):
    # try section-based first
    sections = split_by_sections(text)

    # if enough sections found it should be used
    # otherwise fall back to word-based
    if len(sections) > 3:
        return sections
    else:
        return word_based_split(text)


def embed_and_store(chunks, ticker):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    client = chromadb.PersistentClient(path="chroma_db")
    collection = client.get_or_create_collection(name=ticker)

    for i, chunk in enumerate(chunks):
        embedding = model.encode(chunk).tolist()
        collection.add(
            documents=[chunk],
            embeddings=[embedding],
            ids=[f"{ticker}_chunk_{i}"]
        )

    return collection

if __name__ == "__main__":
    from sec_fetcher import get_10k_text

    text = get_10k_text("AAPL")
    chunks = split_into_chunks(text)

    print(f"Total chunks: {len(chunks)}")
    for i, chunk in enumerate(chunks):
        print(f"\n--- Chunk {i+1} ({len(chunk.split())} words) ---")
        print(chunk[:200])
