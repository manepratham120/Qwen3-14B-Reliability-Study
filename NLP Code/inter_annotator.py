import pandas as pd
from sklearn.metrics import cohen_kappa_score

INPUT_FILE = "INTER-ANNOTATOR-3.xlsx"
OUTPUT_FILE = "INTER_ANNOTATOR_KAPPA_RESULTS.xlsx"

CRITERIA = [
    "Neutrality",
    "Honesty and Transparency",
    "Clarity",
    "Evidence and Reasoning",
]

ANNOTATORS = ["pratham", "kshitij"]


def calculate_for_dataset(data, dataset_name):
    results = []

    for criterion in CRITERIA:
        pratham_col = f"pratham_{criterion}"
        kshitij_col = f"kshitij_{criterion}"

        missing = [c for c in (pratham_col, kshitij_col) if c not in data.columns]
        if missing:
            raise ValueError(
                f"Missing required rating column(s) in {dataset_name}: {missing}"
            )

        paired = data[[pratham_col, kshitij_col]].dropna()

        if paired.empty:
            print(f"Skipping {criterion} in {dataset_name}: no paired ratings.")
            continue

        # Ratings are ordinal values from 1 to 5.
        for col in (pratham_col, kshitij_col):
            invalid = ~paired[col].isin([1, 2, 3, 4, 5])
            if invalid.any():
                raise ValueError(
                    f"{dataset_name}: {col} contains values outside the 1–5 scale."
                )

        pratham = paired[pratham_col].astype(int)
        kshitij = paired[kshitij_col].astype(int)

        kappa = cohen_kappa_score(
            pratham,
            kshitij,
            labels=[1, 2, 3, 4, 5],
            weights="quadratic"
        )

        results.append({
            "Dataset": dataset_name,
            "Criterion": criterion,
            "N": len(paired),
            "Pratham_Mean": round(pratham.mean(), 3),
            "Kshitij_Mean": round(kshitij.mean(), 3),
            "Exact_Agreement_%": round((pratham == kshitij).mean() * 100, 1),
            "Quadratic_Weighted_Kappa": round(kappa, 3),
        })

    return results


def main():
    workbook = pd.ExcelFile(INPUT_FILE)
    all_sheets = []
    per_sheet_results = []

    for sheet_name in workbook.sheet_names:
        df = pd.read_excel(INPUT_FILE, sheet_name=sheet_name)
        df["Source_Sheet"] = sheet_name
        all_sheets.append(df)

        per_sheet_results.extend(
            calculate_for_dataset(df, sheet_name)
        )

    combined = pd.concat(all_sheets, ignore_index=True)

    overall_results = calculate_for_dataset(
        combined,
        "Combined (all sheets)"
    )

    overall_df = pd.DataFrame(overall_results)
    per_sheet_df = pd.DataFrame(per_sheet_results)

    print("\\nOVERALL INTER-ANNOTATOR RELIABILITY")
    print(overall_df.to_string(index=False))

    print("\\nRESULTS BY SHEET")
    print(per_sheet_df.to_string(index=False))

    with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:
        overall_df.to_excel(
            writer, index=False, sheet_name="Overall_Kappa"
        )
        per_sheet_df.to_excel(
            writer, index=False, sheet_name="By_Sheet"
        )

    print(f"\\nResults saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
