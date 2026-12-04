# Coral Reef Bleaching Analysis (DATA3888)

Individual discipline assignment analysing the global Reef Check dataset joined with CoRTAD sea-surface-temperature variables.

## What I did

1. **Exploratory analysis (2014–2017):** Pearson correlation heatmap and scatter plots to test a claim that four temperature variables (Temperature Mean, TSA Frequency, Temperature Kelvin SD, TSA DHW SD) drive bleaching.
2. **Visualisation:** an interactive `leaflet` map of reefs, coloured by average bleaching, with environmental variables in pop-ups.
3. **Modelling:** converted bleaching into presence/absence, used an 80/20 train/test split, and compared a logistic regression on the proposed variables with one using the top variables from random-forest importance.

## Tech

R · Quarto · dplyr/tidyr · ggplot2 · corrplot · leaflet · caret · randomForest · pROC

## Results

- All four proposed variables correlate only weakly with bleaching (|r| ≤ 0.14), so the original claim was not supported.
- Random-forest importance ranked **TSA, SSTA, Temperature Mean and ClimSST** as the top predictors.
- The model using those variables reached **AUC 0.557**, compared with **0.511** for the proposed variables. Both are weak, but feature selection helped.

## Files

- `reef_assignment.qmd`: source analysis
- `reef_assignment.html`: rendered, self-contained report
- `Figure_1_Correlation_Heatmap.png`, `Figure_2_Key_Relationships.png`: exported figures

To re-render the report, place `Reef_Check_with_cortad_variables_with_annual_rate_of_SST_change.csv` (course-supplied, not included) next to the `.qmd` and run `quarto render reef_assignment.qmd`.
