# FinBase Policy Help Desk

A document-grounded financial customer support demo built for the AI/ML engineering assignment. It reads the six supplied PDFs and answers questions with page-level source excerpts.

## Quick start

Install Python 3.10 or newer. From this folder run

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python app.py
```

Open http://localhost:8000 in your browser. On macOS/Linux use `.venv/bin/python` in place of the Windows interpreter path.

The default mode runs locally without an API key. It extracts relevant sentences from the documents. To enable actual LLM generation, set the following environment variables in the same terminal before starting the app.

```powershell
$env:FINBASE_MODE = "llm"
$env:GROQ_API_KEY = "your-groq-api-key"
$env:GROQ_MODEL = "openai/gpt-oss-20b"
.\.venv\Scripts\python app.py
```

Groq mode sends retrieved excerpts and the question to Groq and may incur charges depending on your project and quota. Free-tier availability varies. Use an authorized key from Groq Console. Do not commit or share it. If the provider call fails, the UI displays an error. Remove FINBASE_MODE to return to local mode.

## Architecture

Documents → PDF extraction → cleaning → overlapping section chunks → TF-IDF vectors → cosine similarity search → relevant excerpts → extractive answer or LLM → answer with references.

- Each chunk retains its filename, page and section when available. The repeated FAQ directory beginning at Section 23 is skipped to reduce duplicate matches.
- TF-IDF is a sparse lexical embedding. It is inexpensive and reproducible, but does not capture meaning as well as a semantic embedding model.
- The in-memory vector index is rebuilt at startup. A persistent vector database would be useful for larger collections.
- The top four matching chunks are considered. A minimum score filters weak matches. The LLM is instructed to use the excerpts and admit missing information.
- Follow-up questions can use the previous question as additional retrieval context. This is limited conversational memory.
- The local mode is extractive and does not generate a new answer with an LLM. LLM mode is available for the full generation path.

## Try these questions

- What is the minimum age for a personal loan?
- What is the daily UPI limit?
- Does the digital savings account have a minimum balance requirement?
- What is the Neo credit card foreign currency markup?

Expand a source to inspect the retrieved text. Policy examples are supplied assignment data and should not be treated as current financial advice.

## Evaluation

Run `python evaluate.py` with dependencies installed. This prints retrieval hit checks, answer phrase checks and sources for a small test set. These checks are smoke tests, not a full measure of correctness or groundedness. Review the answers against the cited pages, especially numeric limits and exceptions. For LLM evaluation, manually check answer correctness, faithfulness and citation accuracy on a larger held-out set.

## API

- GET /health returns application status.
- POST /api/ask accepts JSON with `question` and optional `history` strings. It returns `answer`, `sources` and `mode`.

Example request body

```json
{"question":"What is the daily UPI limit?"}
```

## Configuration and hosting

PORT defaults to 8000 and HOST defaults to 127.0.0.1. Set HOST to 0.0.0.0 and PORT to the platform-provided port when deploying to a hosting service. Install requirements and start with `python app.py`. The included lightweight server is intended for demonstration. A production deployment needs a production application server, operational monitoring and an appropriate deployment review.

A public URL must be created on a hosting account by the submitter. The included application has been tested locally. The optional remote model integration requires a valid key and network access.

## Files

- app.py — ingestion, retrieval, answer generation and HTTP endpoints
- index.html — customer question interface and expandable references
- data/ — six provided PDFs
- test_app.py — local HTTP and retrieval smoke tests (run with python -m unittest test_app)`n- evaluate.py — reproducible local evaluation
- VIDEO_SCRIPT.md — guide for the required five-minute recording

## Limitations and improvements

PDF extraction can flatten tables or split sentences across pages. Retrieval can select nearby but irrelevant passages. A matching score alone cannot establish that an answer is supported. Improve with layout-aware parsing, semantic embeddings, reranking and a larger labeled evaluation set. Check citations and numerical conditions manually before relying on answers.

## Submission checklist

1. Run the app and evaluation locally and review the results.
2. Publish this folder to your GitHub repository.
3. Deploy the app to your hosting account and verify the public URL.
4. Record your own five-minute walkthrough using VIDEO_SCRIPT.md.
5. Include the repository URL, working URL and video link in your submission.


