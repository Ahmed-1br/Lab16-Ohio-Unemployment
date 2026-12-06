"""
Program: Lab16_Ahmed-1.py
Author: Ahmed Ibrahim
Purpose: Read Ohio's monthly unemployment rates and save a line graph.
Starter code: None. Data provided in OHUR.csv.
Date: December 5, 2026
"""

import csv
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt

project_folder = Path(__file__).resolve().parent
dates = []
rates = []

with (project_folder / "OHUR.csv").open(encoding="utf-8-sig", newline="") as file:
    reader = csv.reader(file)
    header = next(reader)

    columns = {}
    for index, name in enumerate(header):
        columns[name] = index

    for row in reader:
        try:
            date = datetime.strptime(row[columns["DATE"]], "%Y-%m-%d")
            rate = float(row[columns["OHUR"]])
        except (ValueError, IndexError):
            continue

        dates.append(date)
        rates.append(rate)

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(dates, rates, color="royalblue")
ax.set_title(f"Ohio Unemployment (by Month): {dates[0].year}-{dates[-1].year}")
ax.set_xlabel("Date")
ax.set_ylabel("Unemployment Rate (%)")
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(project_folder / "ohio_unemployment.png", dpi=150)
plt.close(fig)

