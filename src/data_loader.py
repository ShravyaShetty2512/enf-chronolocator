import pandas as pd


def load_and_resample_grid_data(csv_path):
    """
    Loads grid frequency data and resamples it to 1-second intervals.
    """
    print(f"Loading ground truth data from {csv_path}...")

    # Read CSV and parse timestamps as datetime objects
    df = pd.read_csv(csv_path, parse_dates=["timestamp"])

    # Set timestamp as index for time-series resampling
    df.set_index("timestamp", inplace=True)

    # Resample to 1-second intervals and fill gaps with linear interpolation
    df_resampled = df.resample("1s").interpolate(method="linear")

    print(f"Data successfully resampled. Total seconds loaded: {len(df_resampled)}")
    return df_resampled


if __name__ == "__main__":
    test_path = "data/ground_truth/sample_grid.csv"
    try:
        grid_df = load_and_resample_grid_data(test_path)
        print(grid_df.head(20))
        print("\nMissing (NaN) values:", grid_df["frequency"].isna().sum())
    except FileNotFoundError:
        print(f"Could not find {test_path}. Check that sample_grid.csv is in data/ground_truth/.")