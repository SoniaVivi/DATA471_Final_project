import sys
import joblib
import numpy as np
import pandas as pd

MODEL = "models/task13.joblib"
KEY = ["FlightDate", "Tail_Number", "Origin", "CRSDepTime"]

def to_minutes(hhmm):
    return hhmm // 100*60 + hhmm%100

def load_inputs(x_path, txt_path, cols):
    X = pd.read_csv(x_path, sep=r"\s+", header=None, names=cols)
    keys = pd.read_csv(txt_path, sep="|", header=None, dtype=str)
    keys = keys.apply(lambda c: c.str.split("=", n=1).str[1].str.strip())
    keys.columns = KEY
    keys["CRSDepTime"] = keys["CRSDepTime"].astype(int)
    return X, keys

def build_features(X, keys, legs):

    # Leg order per aircraft, per day
    L = legs.drop_duplicates(KEY).sort_values(["FlightDate", "Tail_Number", "CRSDepTime"])
    L["pos"] = L.groupby(["FlightDate", "Tail_Number"]).cumcount()

    # Join previous leg
    f = keys.merge(L[KEY + ["pos"]], on=KEY, how="left")
    prev = L[["FlightDate", "Tail_Number", "pos", "CRSArrTime", "DepDelay"]].assign(pos=L["pos"] + 1)
    f = f.merge(prev, on=["FlightDate", "Tail_Number", "pos"], how="left")

    # Leakage rule, previous leg must arrive before departure
    turn = to_minutes(f["CRSDepTime"]) - to_minutes(f["CRSArrTime"])
    ok = turn > 0

    out = X.copy()
    out["dep_min"] = to_minutes(X["crs_dep_hhmm"])
    out["turn"] = turn.where(ok)
    out["prev_dep_delay"] = f["DepDelay"].where(ok)
    return out

if __name__ == "__main__":
    x_path, txt_path, legs_path, out_path = sys.argv[1:5]
    saved = joblib.load(MODEL)
    X, keys = load_inputs(x_path, txt_path, saved["columns"])
    legs = pd.read_csv(legs_path, dtype={"Tail_Number": str})
    pred = saved["model"].predict(build_features(X, keys, legs))
    np.savetxt(out_path, pred, fmt="%d")

