"""Portfolio-added independent arithmetic check from original RapidMiner screenshots."""
import csv,json
from pathlib import Path
root=Path(__file__).resolve().parents[1]
with (root/"evidence/confusion_matrices.csv").open() as f:
    rows=list(csv.DictReader(f))
metrics=[]
for row in rows:
    tn,fp,fn,tp=(int(row[x]) for x in ("tn","fp","fn","tp"))
    n=tn+fp+fn+tp
    metrics.append({"model":row["model"],"evaluated":n,
                    "accuracy_pct":round(100*(tn+tp)/n,2),
                    "default_recall_pct":round(100*tp/(tp+fn),2),
                    "default_precision_pct":round(100*tp/(tp+fp),2),
                    "default_f1_pct":round(100*2*tp/(2*tp+fp+fn),2),
                    "specificity_pct":round(100*tn/(tn+fp),2),
                    "missed_defaults":fn,"false_positives":fp,
                    "majority_baseline_accuracy_pct":round(100*(tn+fp)/n,2)})
assert [(m["accuracy_pct"],m["default_recall_pct"]) for m in metrics]==[(89.27,3.02),(85.44,27.14)]
print(json.dumps(metrics,indent=2))
