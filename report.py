import pandas as pd
import os
import argparse

def calculate_metrics(df):
    df["CTR"] = df["Clicks"] / df["Impressions"]
    df["CPC"] = df["Cost"] / df["Clicks"]
    df["ROAS"] = df["Revenue"] / df["Cost"]

    # Clean edge cases (division by zero, inf values)
    df[["CTR", "CPC", "ROAS"]] = (
        df[["CTR", "CPC", "ROAS"]]
        .replace([float("inf"), -float("inf")], 0)
        .fillna(0)
    )

    return df


def apply_flags(df, ctr_threshold, roas_threshold):
    def evaluate(row):
        flags = []

        if row["CTR"] < ctr_threshold:
            flags.append("Low CTR")

        if row["ROAS"] < roas_threshold:
            flags.append("Low ROAS")

        return ", ".join(flags) if flags else "OK"

    df["Flag"] = df.apply(evaluate, axis=1)
    return df


def format_output(df):
    df["CTR (%)"] = (df["CTR"] * 100).round(2)
    df["CPC"] = df["CPC"].round(2)
    df["ROAS"] = df["ROAS"].round(2)

    return df[
        [
            "Campaign",
            "Impressions",
            "Clicks",
            "Cost",
            "Revenue",
            "CTR (%)",
            "CPC",
            "ROAS",
            "Flag",
        ]
    ]


def main():
    parser = argparse.ArgumentParser(description="Automated Campaign Reporting Pipeline")

    parser.add_argument("--input", type=str, default="data/campaign.csv")
    parser.add_argument("--output", type=str, default="output/report.csv")
    parser.add_argument("--ctr_threshold", type=float, default=0.01)
    parser.add_argument("--roas_threshold", type=float, default=2.0)

    args = parser.parse_args()

    # Ensure output folder exists
    os.makedirs(os.path.dirname(args.output), exist_ok=True)

    # Load data
    df = pd.read_csv(args.input)

    # Process pipeline
    df = calculate_metrics(df)
    df = apply_flags(df, args.ctr_threshold, args.roas_threshold)
    final_df = format_output(df)

    # Save output
    final_df.to_csv(args.output, index=False)

    # Insight summary (this is what makes it stand out)
    flagged = len(final_df[final_df["Flag"] != "OK"])
    total = len(final_df)

    print("✅ Report generated successfully")
    print(f"📁 Output file: {args.output}")
    print("\n📊 Summary:")
    print(f"- Total campaigns: {total}")
    print(f"- Flagged campaigns: {flagged}")
    print(f"- Healthy campaigns: {total - flagged}")
    print("\nPreview:")
    print(final_df.head())


if __name__ == "__main__":
    main()