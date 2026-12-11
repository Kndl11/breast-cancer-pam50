"""PAM50 subtype classifier: model comparison, official-split evaluation,
out-of-sample per-patient probabilities. Seed 42 everywhere."""
import warnings; warnings.filterwarnings("ignore")
import json, hashlib, sys
import numpy as np, pandas as pd
from sklearn.model_selection import train_test_split, RepeatedStratifiedKFold, cross_val_score, cross_val_predict, StratifiedKFold
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

SEED = 42
CSV, OUT = sys.argv[1], sys.argv[2]
PAM50 = ["ACTR3B","ANLN","BAG1","BCL2","BIRC5","BLVRA","CCNB1","CCNE1","CDC20","CDC6","CDH3","CENPF","CEP55","CXXC5","EGFR","ERBB2","ESR1","EXO1","FGFR4","FOXA1","FOXC1","GPR160","GRB7","KIF2C","KRT14","KRT17","KRT5","MAPT","MDM2","MELK","MIA","MKI67","MLPH","MMP11","MYBL2","MYC","NAT1","NDC80","NUF2","ORC6","PGR","PHGDH","PTTG1","RRM2","SFRP1","SLC39A6","TMEM45B","TYMS","UBE2C","UBE2T"]

sha = hashlib.sha256(open(CSV,"rb").read()).hexdigest()
df = pd.read_csv(CSV, index_col=0)
genes = [g for g in PAM50 if g in df.columns]
X, y = df[genes], df["Subtipo"]
print(f"SHA256 {sha}\nshape {df.shape}, PAM50 genes found {len(genes)}, missing {[g for g in PAM50 if g not in genes]}")
print("nulls in PAM50 cols:", int(X.isna().sum().sum()), "| duplicated IDs:", int(df.index.duplicated().sum()))

# Official frozen split (same as baseline notebook)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, stratify=y, random_state=SEED)

models = {
  "RandomForest (baseline)": RandomForestClassifier(random_state=SEED),
  "RandomForest 500 balanced": RandomForestClassifier(n_estimators=500, class_weight="balanced", random_state=SEED),
  "LogReg L2 (scaled)": make_pipeline(StandardScaler(), LogisticRegression(C=0.1, max_iter=5000, random_state=SEED)),
  "SVM RBF (scaled, prob)": make_pipeline(StandardScaler(), SVC(C=1, probability=True, random_state=SEED)),
  "HistGradientBoosting": HistGradientBoostingClassifier(random_state=SEED),
}
cv = RepeatedStratifiedKFold(n_splits=5, n_repeats=10, random_state=SEED)
rows = []
for name, m in models.items():
    cv_tr = cross_val_score(m, X_tr, y_tr, cv=cv, scoring="accuracy")   # model selection: train only
    m.fit(X_tr, y_tr); te = accuracy_score(y_te, m.predict(X_te))
    rows.append((name, cv_tr.mean(), cv_tr.std(), te))
cmp = pd.DataFrame(rows, columns=["model","cv_train_mean","cv_train_std","test_acc"]).sort_values("cv_train_mean", ascending=False)
print("\n== Model comparison (selection by CV on the 97 train patients only) ==\n", cmp.round(3).to_string(index=False))
best_name = cmp.iloc[0]["model"]; best = models[best_name]
print("Selected:", best_name)

best.fit(X_tr, y_tr); pred_te = best.predict(X_te)
classes = list(best.classes_)
cm = pd.DataFrame(confusion_matrix(y_te, pred_te, labels=classes), index=[f"true {c}" for c in classes], columns=[f"pred {c}" for c in classes])
rep = classification_report(y_te, pred_te, labels=classes, output_dict=True)
print(f"\n== Official test split (n={len(y_te)}) ==\naccuracy {accuracy_score(y_te,pred_te):.3f}\n", cm.to_string(), "\n", classification_report(y_te, pred_te, labels=classes, digits=3))
base_rf = models["RandomForest (baseline)"]
cv_all = {n: cross_val_score(m, X, y, cv=cv, scoring="accuracy") for n, m in [(best_name, best), ("RandomForest (baseline)", base_rf)]}
for n, s in cv_all.items(): print(f"Repeated 5x10 CV on all 130 — {n}: {s.mean():.3f} ± {s.std():.3f}")
maj = y_tr.value_counts().idxmax(); print(f"Majority-class baseline on test ({maj}): {np.mean(y_te==maj):.3f}")

# Out-of-sample probabilities: train patients via 5-fold CV inside train; test patients via model fit on train
P = pd.DataFrame(index=df.index, columns=classes, dtype=float)
P.loc[X_tr.index] = cross_val_predict(best, X_tr, y_tr, cv=StratifiedKFold(5, shuffle=True, random_state=SEED), method="predict_proba")
P.loc[X_te.index] = best.predict_proba(X_te)
mu, sd = X_tr.mean(), X_tr.std()       # z-scores use train statistics only
Z = (X - mu) / sd
out = pd.DataFrame(index=df.index)
out.index.name = "patient_id"
out["split"] = np.where(df.index.isin(X_te.index), "test", "train")
out["true_subtype"] = y
out["predicted_subtype"] = P.idxmax(axis=1)
for c in classes: out[f"prob_{c.replace(' ','_')}"] = P[c].round(3)
out["confidence"] = P.max(axis=1).round(3)
s = np.sort(P.values, axis=1); out["margin_top2"] = (s[:,-1]-s[:,-2]).round(3)
out["confidence_level"] = pd.cut(out["confidence"], [0,0.5,0.7,1.01], labels=["low","moderate","high"], right=False)
out["prediction_matches_label"] = out["predicted_subtype"] == out["true_subtype"]
out["top3_high_genes"] = Z.apply(lambda r: ";".join(r.nlargest(3).index), axis=1)
out["top3_low_genes"] = Z.apply(lambda r: ";".join(r.nsmallest(3).index), axis=1)
for g in ["ESR1","PGR","ERBB2","MKI67"]: out[f"z_{g}"] = Z[g].round(2)
out.to_csv(f"{OUT}/patient_predictions.csv")
print("\nOut-of-sample accuracy, all 130:", round(out.prediction_matches_label.mean(),3),
      "| train(OOF):", round(out[out.split=='train'].prediction_matches_label.mean(),3),
      "| test:", round(out[out.split=='test'].prediction_matches_label.mean(),3))
print(out.confidence_level.value_counts().to_string())
print("Mismatches:\n", out[~out.prediction_matches_label][["split","true_subtype","predicted_subtype","confidence"]].to_string())
json.dump({"csv_sha256":sha,"seed":SEED,"genes_used":genes,"selected_model":best_name,
  "comparison":cmp.to_dict("records"),"test_accuracy":accuracy_score(y_te,pred_te),
  "confusion_matrix":cm.to_dict(),"per_class":rep,
  "repeated_cv_all130":{k:[float(v.mean()),float(v.std())] for k,v in cv_all.items()},
  "train_ids":list(X_tr.index),"test_ids":list(X_te.index)}, open(f"{OUT}/classifier_metrics.json","w"), indent=1, default=str)
