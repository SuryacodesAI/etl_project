import pandas as pd


def extract():
    """Read CSV file"""
    print("📥 Extracting data...")
    df = pd.read_csv("data/Employee.csv")
    return df


def transform(df):
    """Clean and transform data"""
    print("🔄 Transforming data...")

    # Remove duplicates
    df = df.drop_duplicates()

    # Handle missing values
    df = df.fillna({
        "Education": "Unknown",
        "City": "Unknown",
        "Gender": "Unknown",
        "EverBenched": "No",
        "PaymentTier": df["PaymentTier"].median(),
        "Age": df["Age"].median(),
        "ExperienceInCurrentDomain": df["ExperienceInCurrentDomain"].median()
    })

    # Convert Yes/No to 1/0
    df["EverBenched"] = df["EverBenched"].map({"Yes": 1, "No": 0})

    # Create new feature: Experience Level
    df["ExperienceLevel"] = df["ExperienceInCurrentDomain"].apply(
        lambda x: "Junior" if x <= 2 else "Mid" if x <= 5 else "Senior"
    )

    # Create Age Group
    df["AgeGroup"] = pd.cut(
        df["Age"],
        bins=[18, 25, 35, 50, 65],
        labels=["Young", "Adult", "MidAge", "Senior"]
    )

    return df


def load(df):
    """Save transformed data"""
    print("📤 Loading data...")

    output_path = "data/employee_processed.csv"
    df.to_csv(output_path, index=False)

    print(f"✅ Data saved to {output_path}")


def main():
    print("🚀 Starting ETL Pipeline")

    df = extract()
    df = transform(df)
    load(df)

    print("🎯 ETL Pipeline Completed Successfully!")


if __name__ == "__main__":
    main()