import sys
import pandas as pd
import matplotlib.pyplot as plt


def plot_csv(csv_path: str, subplots: bool = False) -> None:
    df = pd.read_csv(csv_path, skiprows=2)

    if df.shape[1] < 2:
        raise ValueError("CSV must contain at least an x column and one y column.")

    x_col = df.columns[0]
    y_cols = df.columns[1:5]

    # Convert y columns to numeric (invalid values become NaN)
    for col in y_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Parse x as datetime if it looks like dates/timestamps; otherwise keep as-is
    try:
        x_values = pd.to_datetime(df[x_col])
    except (ValueError, TypeError):
        x_values = df[x_col]

    if subplots:
        fig, axes = plt.subplots(len(y_cols), 1, figsize=(9, 10), sharex=True)
        for ax, col in zip(axes, y_cols):
            ax.plot(x_values, df[col], marker="o", markersize=3, label=col)
            ax.set_ylabel(col)
            ax.grid(True, linestyle="--", alpha=0.5)
            ax.legend(loc="upper left")
        axes[-1].set_xlabel(x_col)
        fig.suptitle(f"Series from {csv_path}")
    else:
        fig, ax = plt.subplots(figsize=(10, 6))
        for col in y_cols:
            ax.plot(x_values, df[col], marker="o", markersize=3, label=col)
        ax.set_title(f"Comparison of {', '.join(y_cols)}")
        ax.set_xlabel(x_col)
        ax.set_ylabel("Value")
        ax.grid(True, linestyle="--", alpha=0.5)
        ax.legend()

    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    path = "scope3.csv"
    use_subplots = "--subplots" in sys.argv
    plot_csv(path, subplots=use_subplots)