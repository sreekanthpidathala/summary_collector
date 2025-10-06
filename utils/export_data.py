import pandas as pd
import os

def export_to_csv_excel(data, output_folder="output"):
    """
    Exports the full resource list to CSV and Excel.
    """
    os.makedirs(output_folder, exist_ok=True)
    df = pd.DataFrame(data)

    # Flatten tags for readability
    if "Tags" in df.columns:
        df["Tags"] = df["Tags"].apply(
            lambda t: ", ".join(f"{k}={v}" for k, v in t.items()) if isinstance(t, dict) else ""
        )

    csv_path = os.path.join(output_folder, "aws_resources.csv")
    xlsx_path = os.path.join(output_folder, "aws_resources.xlsx")

    df.to_csv(csv_path, index=False)
    df.to_excel(xlsx_path, index=False, engine="openpyxl")


def export_summary(data, output_folder="output"):
    """
    Creates a summary by Account + Service showing resource counts.
    """
    if not data:
        print("⚠️ No data found to summarize.")
        return

    os.makedirs(output_folder, exist_ok=True)
    df = pd.DataFrame(data)

    # Group by AccountId, AccountName, Service and count
    summary_df = (
        df.groupby(["AccountId", "AccountName", "Service"])
        .size()
        .reset_index(name="ResourceCount")
        .sort_values(by=["AccountName", "Service"])
    )

    csv_summary = os.path.join(output_folder, "aws_resource_summary.csv")
    xlsx_summary = os.path.join(output_folder, "aws_resource_summary.xlsx")

    summary_df.to_csv(csv_summary, index=False)
    summary_df.to_excel(xlsx_summary, index=False, engine="openpyxl")

    print(f"📊 Summary generated with {len(summary_df)} rows.")
