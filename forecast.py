import argparse
import pandas as pd
import matplotlib.pyplot as plt


# 1. Get CSV filename and column names from the user
parser = argparse.ArgumentParser(
    description="Monthly Time Series Forecasting using Moving Average"
)

parser.add_argument("file", help="Path to monthly CSV dataset")
parser.add_argument("--date-column", default="Date")
parser.add_argument("--value-column", default="Sales")

args = parser.parse_args()

# 2. Load the dataset
data = pd.read_csv(args.file)

print("\nMONTHLY TIME SERIES FORECASTING")
print("--------------------------------")

# 3. Validate required columns
if args.date_column not in data.columns:
    raise ValueError(f"Date column '{args.date_column}' not found.")

if args.value_column not in data.columns:
    raise ValueError(f"Value column '{args.value_column}' not found.")

# 4. Prepare the data
data[args.date_column] = pd.to_datetime(
    data[args.date_column], errors="coerce"
)

data[args.value_column] = pd.to_numeric(
    data[args.value_column], errors="coerce"
)

data = data.dropna(
    subset=[args.date_column, args.value_column]
)

data = data.sort_values(args.date_column)

# Convert observations to monthly periods
data["Month"] = data[args.date_column].dt.to_period("M")

monthly_data = data.groupby("Month")[args.value_column].mean()

# Check that enough data is available
if len(monthly_data) < 12:
    raise ValueError("At least 12 months of data is required.")

# 5. Calculate 12-month moving average
moving_average = monthly_data.rolling(window=12).mean()

# 6. Forecast the next 12 months
history = list(monthly_data.values)
forecast_values = []

for i in range(12):
    next_prediction = sum(history[-12:]) / 12
    forecast_values.append(next_prediction)
    history.append(next_prediction)

forecast_dates = pd.period_range(
    start=monthly_data.index[-1] + 1,
    periods=12,
    freq="M"
)

# 7. Create forecast DataFrame
forecast_data = pd.DataFrame({
    "Month": forecast_dates.astype(str),
    "Forecast": forecast_values
})

forecast_data.to_csv("forecast_output.csv", index=False)

# 8. Save historical moving average
historical_data = pd.DataFrame({
    "Month": monthly_data.index.astype(str),
    "Actual": monthly_data.values,
    "12_Month_Moving_Average": moving_average.values
})

historical_data.to_csv("moving_average_output.csv", index=False)

# 9. Display results
print("\nLast 5 Months of Historical Data:")
print(historical_data.tail().to_string(index=False))

print("\nNext 12 Months Forecast:")
print(forecast_data.to_string(index=False))

# 10. Generate forecast plot
plt.figure(figsize=(12, 6))

plt.plot(
    monthly_data.index.to_timestamp(),
    monthly_data.values,
    label="Actual Data",
    marker="o"
)

plt.plot(
    moving_average.index.to_timestamp(),
    moving_average.values,
    label="12-Month Moving Average",
    linewidth=2
)

plt.plot(
    forecast_dates.to_timestamp(),
    forecast_values,
    label="12-Month Forecast",
    marker="o",
    linestyle="--"
)

plt.title("Monthly Time Series Forecast using Moving Average")
plt.xlabel("Month")
plt.ylabel(args.value_column)
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("forecast_plot.png", dpi=300)
plt.show()

print("\nProject completed successfully!")
print("Generated files:")
print("1. forecast_plot.png")
print("2. forecast_output.csv")
print("3. moving_average_output.csv")
