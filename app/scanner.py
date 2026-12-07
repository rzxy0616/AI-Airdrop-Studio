"""MVP scanner: validates the curated directory and writes a safety report."""
import json
from datetime import datetime, timezone
from pathlib import Path
from app.risk_rules import assess

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

def main():
    source = json.loads((DATA / "opportunities.json").read_text(encoding="utf-8"))
    checked = [{"id": item.get("id"), **assess(item)} for item in source.get("opportunities", [])]
    report = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "scanned_sources": len(checked),
        "blocked": sum(x["decision"] == "blocked" for x in checked),
        "manual_review": sum(x["decision"] == "manual_review" for x in checked),
        "results": checked,
        "note": "Directory validation only; it does not verify campaign activity, reward eligibility, or wallet receipts."
    }
    (DATA / "report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
