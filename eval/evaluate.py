import json

def load_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f]

def evaluate(preds, gold):
    tp = fp = fn = 0

    gold_map = {g["journal_id"]: g["items"] for g in gold}

    for p in preds:
        gold_items = gold_map.get(p["journal_id"], [])
        gold_spans = set(g["evidence_span"] for g in gold_items)
        pred_spans = set(i["evidence_span"] for i in p["items"])

        tp += len(pred_spans & gold_spans)
        fp += len(pred_spans - gold_spans)
        fn += len(gold_spans - pred_spans)

    precision = tp / (tp + fp + 1e-9)
    recall = tp / (tp + fn + 1e-9)
    f1 = 2 * precision * recall / (precision + recall + 1e-9)

    return {
        "span_precision": round(precision, 3),
        "span_recall": round(recall, 3),
        "span_f1": round(f1, 3)
    }

if __name__ == "__main__":
    preds = load_jsonl("outputs/predictions.jsonl")
    gold = load_jsonl("data/gold.jsonl")

    metrics = evaluate(preds, gold)
    print(metrics)

    with open("outputs/metrics.json", "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)
