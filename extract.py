import re
import anthropic
from pypdf import PdfReader
from rank_bm25 import BM25Okapi



reader = PdfReader("Tesla_Owner_Manual.pdf")
pages = [page.extract_text() for page in reader.pages]

STOPWORDS = {"a", "an", "the", "i", "do", "does", "how", "what", "where",
             "is", "are", "to", "my", "of", "on", "in", "can", "it"}

def tokenize(text):
    tokens = re.findall(r"[a-z0-9]+", text.lower())
    return [token for token in tokens if token not in STOPWORDS]

bm25 = BM25Okapi([tokenize(p) for p in pages])

question = input("Ask a question: ")
scores = bm25.get_scores(tokenize(question))
top = sorted(range(len(pages)), key=lambda i: scores[i], reverse=True)[:3]

for i in top:
    print(f"\n--- PDF page {i + 1} ---")
    print(pages[i][:300])

context = "\n\n".join(f"[PDF page {i + 1}]\n{pages[i]}" for i in top)

client = anthropic.Anthropic()
response = client.messages.create(
    model = "claude-haiku-5-5",
    max_tokens=1000,
    system="Answer using only the manual pages provided. Cite the PDF page number. If the answer is not in the manual, say 'I don't know.'",
    messages=[{"role": "user", "content": f"{context}\n\nQuestion: {question}"}]
)

print("\n=== Answer ===")
for block in response.content:
    if block.type == "text":
        print(block.text)
