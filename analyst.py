import anthropic
import os
from dotenv import load_dotenv
from retriever import retrieve_chunks
import json 

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def analyze(ticker, metrics):
    # to retrieve relevant chunks for each question
    segments     = retrieve_chunks("what are the revenue segments and their performance?", ticker)
    moat         = retrieve_chunks("what is the competitive advantage and moat?", ticker)
    risks        = retrieve_chunks("what are the main risk factors?", ticker)

    # combine all chunks into context
    context = "\n\n".join(segments + moat + risks)

    
    prompt = f"""
You are an expert equity research analyst specializing in fundamental analysis. Analyze this company based on the 10-K excerpts and financial metrics below.

FINANCIAL METRICS:
{metrics}

10-K EXCERPTS:
{context}

Respond in this exact JSON format:
{{
    "segments": ["segment 1 description", "segment 2 description"],
    "moat": "competitive moat summary in 2-3 sentences",
    "risks": ["risk 1", "risk 2", "risk 3"],
    "red_flags": ["red flag 1", "red flag 2"],
    "verdict": "BUY or HOLD or SELL",
    "verdict_reason": "one sentence explanation"
}}
"""

    response = client.messages.create(
        model="claude-sonnet-4-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )

    raw = response.content[0].text
    
    clean = raw.replace("```json", "").replace("```", "").strip()
    
    return json.loads(clean)

    

if __name__ == "__main__":
    import json
    from fetcher import get_metrics
    from chunker import split_into_chunks, embed_and_store
    from sec_fetcher import get_10k_text

    # get metrics
    metrics = get_metrics("AAPL")

    # get 10-K text and embed it
    text = get_10k_text("AAPL")
    chunks = split_into_chunks(text)
    embed_and_store(chunks, "AAPL")

    # run analysis
    result = analyze("AAPL", metrics)
    print(result)