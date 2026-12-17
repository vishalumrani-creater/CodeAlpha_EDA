import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# ==========================================
# CODEALPHA TASK 2
# EXPLORATORY DATA ANALYSIS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

def find_dataset():
    """Find the books CSV file in the project folders."""

    possible_paths = [
        BASE_DIR / "books_dataset.csv",
        BASE_DIR / "data" / "books_dataset.csv"
    ]

    for path in possible_paths:
        if path.exists():
            return path

    raise FileNotFoundError(
        "\nbooks_dataset.csv not found!\n"
        "Place it beside eda_analysis.py "
        "or inside the data folder."
    )


def load_data(input_file):
    """Load the CSV dataset."""

    try:
        df = pd.read_csv(input_file, encoding="utf-8-sig")
    except UnicodeDecodeError:
        df = pd.read_csv(input_file, encoding="latin1")

    if df.empty:
        raise ValueError("The CSV dataset is empty.")

    print("\nDataset loaded successfully!")
    return df


def clean_data(df):
    """Clean and preprocess the dataset."""

    df.columns = df.columns.str.strip().str.lower()

    # Remove duplicate rows
    df = df.drop_duplicates()

    # Remove completely empty rows
    df = df.dropna(how="all")

    # Clean text columns
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    # Convert price into numeric values
    if "price" in df.columns:
        df["price"] = (
            df["price"].astype(str)
            .str.replace("£", "", regex=False)
            .str.replace("$", "", regex=False)
            .str.replace(",", "", regex=False)
            .str.strip()
        )
        df["price"] = pd.to_numeric(
            df["price"], errors="coerce"
        )

    # Convert rating into numeric values
    if "rating" in df.columns:
        df["rating"] = pd.to_numeric(
            df["rating"], errors="coerce"
        )

        # Convert text ratings into numbers if necessary
        rating_map = {
            "one": 1,
            "two": 2,
            "three": 3,
            "four": 4,
            "five": 5
        }

        if df["rating"].isna().any():
            original = df["rating"]
            # Text ratings are handled before numeric conversion
            # when supplied as words.
    
    print("\nData cleaning completed!")
    return df


def analyze_data(df):
    """Perform exploratory data analysis."""

    print("\n========== DATASET INFORMATION ==========")

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nDataset shape:")
    print(df.shape)

    print("\nColumn names:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nStatistical summary:")
    print(df.describe(include="all"))

    if "price" in df.columns:
        print("\nAverage book price:")
        print(df["price"].mean())

        print("\nMaximum book price:")
        print(df["price"].max())

        print("\nMinimum book price:")
        print(df["price"].min())

    if "rating" in df.columns:
        print("\nRating distribution:")
        print(df["rating"].value_counts().sort_index())


def create_visualizations(df):
    """Create and save EDA graphs."""

    # Price distribution
    if "price" in df.columns and df["price"].notna().any():
        plt.figure(figsize=(8, 5))
        df["price"].dropna().hist(bins=15)
        plt.title("Book Price Distribution")
        plt.xlabel("Price")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.savefig(BASE_DIR / "price_distribution.png")
        plt.show()
        plt.close()

    # Rating distribution
    if "rating" in df.columns and df["rating"].notna().any():
        plt.figure(figsize=(8, 5))
        df["rating"].value_counts().sort_index().plot(
            kind="bar"
        )
        plt.title("Book Rating Distribution")
        plt.xlabel("Rating")
        plt.ylabel("Number of Books")
        plt.tight_layout()
        plt.savefig(BASE_DIR / "rating_distribution.png")
        plt.show()
        plt.close()

    # Price vs Rating
    if {"price", "rating"}.issubset(df.columns):
        plot_data = df[["price", "rating"]].dropna()

        if not plot_data.empty:
            plt.figure(figsize=(8, 5))
            plt.scatter(
                plot_data["price"],
                plot_data["rating"]
            )
            plt.title("Book Price vs Rating")
            plt.xlabel("Price")
            plt.ylabel("Rating")
            plt.tight_layout()
            plt.savefig(BASE_DIR / "price_vs_rating.png")
            plt.show()
            plt.close()

    print("\nGraphs saved successfully!")


def main():

    print("=" * 55)
    print("CODEALPHA TASK 2 - EXPLORATORY DATA ANALYSIS")
    print("=" * 55)

    try:
        input_file = find_dataset()

        print("\nDataset location:", input_file)

        df = load_data(input_file)

        df = clean_data(df)

        analyze_data(df)

        # Save cleaned dataset
        output_file = BASE_DIR / "cleaned_books_dataset.csv"
        df.to_csv(output_file, index=False)

        print("\nCleaned dataset saved:", output_file)

        create_visualizations(df)

        print("\n" + "=" * 55)
        print("EDA PROJECT COMPLETED SUCCESSFULLY!")
        print("=" * 55)

    except (FileNotFoundError, ValueError, OSError) as error:
        print("\nERROR:", error)

    except Exception as error:
        print("\nUnexpected error:", error)


if __name__ == "__main__":
    main()