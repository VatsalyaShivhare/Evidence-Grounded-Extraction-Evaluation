import json
from utils import find_exact_span, has_negation
from rules import detect_candidates

def extract(journal):
    text = journal["text"]
    items = []

    candidates = detect_candidates(text)

    for domain, phrase in candidates:
        span = find_exact_span(text, phrase)
        if not span:
            continue  # SAFETY: drop if not anchorable

        polarity = "absent" if has_negation(text) else "present"

        item = {
            "domain": domain,
            "evidence_span": span,
            "polarity": polarity,
            "time_bucket": "unknown"
        }

        if domain == "emotion":
            item["arousal_bucket"] = "medium"
        else:
            item["intensity_bucket"] = "medium"

        items.append(item)

    return items


if __name__ == "__main__":
    with open("data/journals.jsonl", encoding="utf-8") as f, \
         open("outputs/predictions.jsonl", "w", encoding="utf-8") as out:

        for line in f:
            journal = json.loads(line)
            preds = extract(journal)

            out.write(json.dumps({
                "journal_id": journal["journal_id"],
                "items": preds
            }) + "\n")
