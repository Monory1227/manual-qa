# Manual Q&A

Ask questions about a car owner's manual from the terminal and get an answer with page numbers.

## How it works

1. Extracts the text from a PDF, one page at a time (`pypdf`)
2. Finds the 3 pages that best match your question (BM25 keyword search)
3. Sends those pages to Claude Haiku 5.5, which answers using only them

## Setup

1. Install the libraries:
   ```
   pip install -r requirements.txt
   ```
2. Download your owner's manual as a PDF and save it in this folder as `Tesla_Owner_Manual.pdf`. The manual isn't included in this repo.
3. Set your Anthropic API key (PowerShell):
   ```
   $env:ANTHROPIC_API_KEY = "your-key-here"
   ```

## Usage

```
python extract.py
```

Example question: `How do I restart the touchscreen?`

## What I learned

My first search returned child seat pages for a touchscreen question. Filtering out filler words like "how" and "i" moved the correct page to the top.

## Next steps

- Test accuracy on 30 questions
- Try embeddings for search
- Add a web page