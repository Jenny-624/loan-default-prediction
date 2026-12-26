"""Portfolio-added audit: inspect supplied CSV locally; export counts only.
No record-level information is emitted. Original coursework cleaning took place in Power Query/RapidMiner.
"""
import argparse,csv,json
from collections import Counter
from pathlib import Path

def audit(path):
    for encoding in ("utf-8-sig","cp1252"):
        try:
            with path.open(encoding=encoding,newline="") as f:
                reader=csv.DictReader(f)
                if not reader.fieldnames or not {"Loan_defaulted","Customer_id"}.issubset(reader.fieldnames):
                    raise ValueError("Expected Loan_defaulted and Customer_id columns")
                counts=Counter(); ids=set(); missing_ids=0
                for row in reader:
                    value=(row["Loan_defaulted"] or "").strip()
                    counts[value if value in ("0","1") else "missing" if not value else "invalid"]+=1
                    if value in ("0","1"):
                        identifier=(row["Customer_id"] or "").strip()
                        if identifier:ids.add(identifier)
                        else:missing_ids+=1
                known=counts["0"]+counts["1"]
                return {"encoding":encoding,"total_rows":sum(counts.values()),"known_labels":known,
                        "fully_paid":counts["0"],"defaulted":counts["1"],
                        "missing_label":counts["missing"],"invalid_label":counts["invalid"],
                        "distinct_nonblank_ids_with_known_labels":len(ids),"missing_ids_with_known_labels":missing_ids,
                        "default_rate_pct":round(100*counts["1"]/known,4) if known else None}
        except UnicodeDecodeError: continue
    raise ValueError("CSV encoding not supported")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path",type=Path)
    args=parser.parse_args()
    print(json.dumps(audit(args.csv_path),indent=2))
