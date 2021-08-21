import numpy as np
def inspect_batch(n_samples, defect_types, seed=42):
    rng=np.random.default_rng(seed)
    results=[]
    for i in range(n_samples):
        score=rng.beta(9,1)*100
        defects=[]
        for dtype,prob in defect_types.items():
            if rng.random()<prob: defects.append(dtype)
        results.append({"sample":i+1,"score":round(score,1),"defects":defects,"pass":score>=80 and len(defects)==0})
    passed=sum(1 for r in results if r["pass"])
    defect_counts={d:sum(1 for r in results for dd in r["defects"] if dd==d) for d in defect_types}
    return {"total":n_samples,"passed":passed,"failed":n_samples-passed,
            "yield_pct":round(passed/n_samples*100,1),"defect_counts":defect_counts,
            "avg_score":round(np.mean([r["score"] for r in results]),1)}
if __name__=="__main__":
    defects={"scratch":0.05,"dent":0.03,"color_mismatch":0.02,"dimension_error":0.01}
    print(inspect_batch(200,defects))
