"""
Program Name: Lab16_jluna7-1.py
Author: Jose Luna
Purpose: Reads Ohio's monthly unemployment rate from OHUR.csv and plots it
         as a time-series line chart saved to ohio_unemployment.png.
Resources: Python Crash Course, Chapter 16; data from the FRED Economic
           Data site (https://fred.stlouisfed.org/)
Date: 12/06/26
"""
import csv
from datetime import datetime

import matplotlib.pyplot as plt

FILENAME = "OHUR.csv"
OUTPUT_IMAGE = "ohio_unemployment.png"


def read_unemployment_data(filename):
    """Return lists of dates and unemployment rates read from a CSV file."""
    dates, rates = [], []
    with open(filename, encoding="utf-8") as file:
        reader = csv.reader(file)
        header_row = next(reader)

        for index, column_header in enumerate(header_row):
            if column_header == "DATE":
                date_index = index
            elif column_header == "OHUR":
                rate_index = index

        for row in reader:
            try:
                current_date = datetime.strptime(row[date_index], "%Y-%m-%d")
                rate = float(row[rate_index])
            except (ValueError, IndexError):
                print(f"Skipping bad data: {row}")
            else:
                dates.append(current_date)
                rates.append(rate)
    return dates, rates


def plot_unemployment(dates, rates, output_image):
    """Plot the unemployment rates over time and save the figure."""
    figure, axes = plt.subplots()
    axes.plot(dates, rates)
    axes.set_title("Ohio Unemployment (by Month): 1976 - 2022")
    axes.set_xlabel("Date")
    axes.set_ylabel("Unemp Rate")
    figure.autofmt_xdate()
    figure.savefig(output_image)
    plt.close(figure)


def main():
    """Read the Ohio unemployment data and save a plot of it."""
    dates, rates = read_unemployment_data(FILENAME)
    plot_unemployment(dates, rates, OUTPUT_IMAGE)


if __name__ == "__main__":
    main()