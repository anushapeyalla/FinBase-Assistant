"""Small reproducible retrieval and answer smoke evaluation."""
import json
import app

CASES = [
    ("What is the minimum age for a personal loan?", "FB-POL-PL", "21 years"),
    ("What is the daily UPI limit?", "FB-SOP-PAY", "1,00,000"),
    ("What is the minimum holding period for fixed deposit interest?", "FB-POL-FDW", "7 days"),
    ("Does the digital savings account have a minimum balance requirement?", "FB-POL-SAV", "zero"),
    ("What is the Neo credit card foreign currency markup?", "FB-POL-CC", "3.50%"),
    ("Who won the lunar cheese championship?", "", ""),
]

def main():
    import os
    os.environ.pop("FINBASE_MODE", None)
    app.INDEX = app.Index()
    rows = []
    for question, document, phrase in CASES:
        hits = app.INDEX.retrieve(question)
        result = app.ask(question)
        # Match document code in retrieved text/title or known file mapping.
        mapping = {"FB-POL-PL":"sample_5.pdf","FB-SOP-PAY":"sample_2.pdf",
                   "FB-POL-FDW":"sample_1.pdf","FB-POL-SAV":"sample_4.pdf","FB-POL-CC":"sample_3.pdf"}
        expected = mapping.get(document)
        retrieved = any(c["file"] == expected for _,c in hits) if expected else not hits
        correct = phrase.lower() in result["answer"].lower() if phrase else "could not find" in result["answer"].lower()
        rows.append({"question":question,"retrieval_hit":retrieved,"answer_phrase_match":correct,
                     "answer":result["answer"],"sources":[s["file"] for s in result["sources"]]})
    print(json.dumps(rows, indent=2, ensure_ascii=True))
    print(f"Retrieval hits: {sum(r['retrieval_hit'] for r in rows)}/{len(rows)}")
    print(f"Answer phrase matches: {sum(r['answer_phrase_match'] for r in rows)}/{len(rows)}")

if __name__ == "__main__":
    main()

