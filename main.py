from fastapi import FastAPI
from pydantic import BaseModel
import itertools
import pandas as pd
import numpy as np
import statsmodels.api as sm
from statsmodels.formula.api import ols

app = FastAPI(title="DOE Optimization Service")

class DOERequest(BaseModel):
    factors: dict
    response: list


@app.get("/")
def home():
    return {"message": "DOE Optimization Service running"}


@app.post("/run_anova")
def run_anova(data: DOERequest):
    try:
        factors = data.factors
        response = data.response

        keys = list(factors.keys())
        values = list(factors.values())

        # Generate factorial design
        design = list(itertools.product(*values))
        df = pd.DataFrame(design, columns=keys)

        # Check response length (must be multiple for replicates)
        if len(response) % len(df) != 0:
            return {
                "error": "Response length must be a multiple of number of combinations (use replicates)",
                "expected_multiple_of": len(df)
            }

        repeats = len(response) // len(df)
        df = pd.concat([df] * repeats, ignore_index=True)
        df["Output"] = response

        # Convert factors to categorical
        for k in keys:
            df[k] = df[k].astype("category")

        formula = "Output ~ " + " + ".join(keys)

        model = ols(formula, data=df).fit()
        anova_table = sm.stats.anova_lm(model, typ=2)

        # 🔑 FIX: replace NaN / inf with None (JSON safe)
        anova_table = anova_table.replace([np.nan, np.inf, -np.inf], None)

        significant = anova_table[anova_table["PR(>F)"] != None]
        significant = significant[significant["PR(>F)"] < 0.05]

        return {
            "formula_used": formula,
            "anova_table": anova_table.reset_index().to_dict(orient="records"),
            "significant_factors": significant.reset_index().to_dict(orient="records")
        }

    except Exception as e:
        return {
            "error": "ANOVA computation failed",
            "details": str(e)
        }
