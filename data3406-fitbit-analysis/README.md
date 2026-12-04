# Fitbit Activity Analysis (DATA3406)

My individual checkpoints from a group project (group CC05-1) on the public Fitbit step-count dataset (April–May 2016). Our driving question was: **do participants show patterns of high or low activity by day of the week?** Only my own notebooks are included here.

## What I did

- **Checkpoint 1:** loaded the daily, hourly and minute-level step files for three participants. I ran data-quality checks (IDs, blanks, invalid values, duplicates), reshaped the minute data from wide to long, and found missing and incomplete days. I also compared daily and minute statistics, overnight vs. daytime activity, and weekdays vs. weekends.
- **Checkpoint 2:** focused on one participant to test whether the weekday/weekend difference holds. I compared weekday means and medians, checked whether the pattern repeats across complete weeks, plotted individual days and the daily time series, and ran a sensitivity check that excludes an incomplete boundary date.

Both notebooks follow a literate-programming style: each step states its purpose, the prediction, the result and its limitations.

## Tech

Python · pandas · NumPy · matplotlib · Jupyter

## Results

- Activity levels differed widely between participants: mean daily steps were about 11,371, 2,580 and 916. Two of the three had 10–14 zero-step days.
- For the most active participant, mean daily steps were **≈11,690 on weekdays vs. ≈10,452 on weekends**. Weekends were lower in 2 of 3 complete weeks, and their range was much wider (15,095 vs. 5,995 steps).
- The weekday/weekend difference is real in this sample but does not hold every week. Eight weekend days is too small a sample for a reliable long-term conclusion.

## Data

The Fitbit CSV files (`dailySteps_merged.csv`, `hourlySteps_merged.csv`, `minuteStepsWide_merged.csv`) are not included. Place them next to the notebooks to re-run them.
