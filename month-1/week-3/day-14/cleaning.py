import pandas as pd


def clean_titanic(df: pd.DataFrame) -> pd.DataFrame:

    df = df.copy()

    # Extract passenger titles
    df["Title"] = df["Name"].str.extract(r",\s*([^.]*)\.")[0].str.strip()

    df["Title"] = df["Title"].replace({
        "Mlle": "Miss",
        "Ms": "Miss",
        "Mme": "Mrs"
    })

    common_titles = ["Mr", "Mrs", "Miss", "Master"]

    df.loc[~df["Title"].isin(common_titles), "Title"] = "Rare"

    # Fill missing Age values using title median
    median_age = df.groupby("Title")["Age"].transform("median")

    df["Age"] = df["Age"].fillna(median_age)
    df["Age"] = df["Age"].fillna(df["Age"].median())

    # Fill missing Embarked values
    df["Embarked"] = df["Embarked"].fillna(
        df["Embarked"].mode()[0]
    )

    # Handle missing Cabin values
    df["has_cabin"] = df["Cabin"].notna().astype(int)

    df["deck"] = df["Cabin"].str[0].fillna("Unknown")

    df = df.drop(columns=["Cabin"])

    # Keep original Fare values
    # High fares may represent valid passenger tickets

    # Create family features
    df["family_size"] = df["SibSp"] + df["Parch"] + 1

    df["is_alone"] = (df["family_size"] == 1).astype(int)

    # Convert data types
    df["Sex"] = df["Sex"].astype("category")
    df["Embarked"] = df["Embarked"].astype("category")
    df["Pclass"] = df["Pclass"].astype("category")

    return df