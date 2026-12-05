# Monthly Time Series Forecasting Using Moving Average

## Project Overview

This project implements a monthly time-series forecasting system using the 12-month Moving Average method.

The Python script reads monthly data from a CSV file, calculates the moving average, forecasts the next 12 months, and generates a forecast visualization.

## Objectives

- Read monthly time-series data from a CSV file.
- Process and sort date values.
- Calculate a 12-month moving average.
- Forecast the next 12 months.
- Generate and save a forecast plot.
- Export forecast results to CSV files.

## Technologies Used

- Python
- Pandas
- Matplotlib

## Project Structure

```text
Monthly-Time-Series-Forecasting/
├── forecast.py
├── monthly_data.csv
├── forecast_plot.png
├── forecast_output.csv
├── moving_average_output.csv
└── README.md
```

## How It Works

1. Load monthly data from a CSV file.
2. Convert date and numeric columns into the correct formats.
3. Sort the data chronologically.
4. Calculate the 12-month moving average.
5. Predict the next 12 months using the moving-average method.
6. Generate a plot showing actual values, moving averages, and forecast values.
7. Save the results as CSV files.

## Installation

Install the required libraries:

```bash
pip install pandas matplotlib
```

## How to Run

Run the script using:

```bash
python forecast.py monthly_data.csv
```

For a different CSV file with different column names:

```bash
python forecast.py another_data.csv --date-column Month --value-column Revenue
```

## Output Files

- `forecast_plot.png` – Forecast visualization.
- `forecast_output.csv` – Next 12 months of forecast values.
- `moving_average_output.csv` – Historical data and moving averages.

## Conclusion

This project demonstrates how a 12-month moving average can be applied to monthly time-series data to identify trends and generate basic future forecasts. It also demonstrates data processing, forecasting, and visualization using Python libraries.
