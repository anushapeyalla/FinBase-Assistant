# Five-minute walkthrough guide

Use this as a guide in your own words. Run the application and show the real output while recording.

## 0:00–0:35 — Problem
Explain that customers need answers from FinBase policy documents. The assistant retrieves relevant excerpts and shows references.

## 0:35–1:20 — Architecture
Show the flow in README.md. Explain that PDF text is cleaned, split into overlapping chunks and converted into sparse TF-IDF vectors.

## 1:20–2:05 — Retrieval and generation
Explain cosine similarity and the top matching chunks. Describe the local extractive mode and, if you actually enabled it, the optional LLM mode. Explain that the model receives retrieved excerpts and is asked to cite them.

## 2:05–3:15 — Demo
Ask the personal loan minimum age question. Expand the reference and compare it with the answer. Ask a UPI question, then try an unrelated question to show the fallback.

## 3:15–4:05 — Evaluation
Run evaluate.py. Explain the retrieval hit and phrase checks. Mention that these checks are limited and that manual source review is still needed.

## 4:05–5:00 — Trade-offs and improvements
Explain why the local index keeps setup simple. Discuss PDF table extraction and lexical matching limitations. Describe possible improvements such as semantic embeddings, reranking and more evaluation examples.

