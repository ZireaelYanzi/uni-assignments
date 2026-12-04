# House Price Regression (DATA2002, group project)

Group L17G03: Andrew Fraser, Saifullah Tawsif, Alison Liu, Jason Li and Anand Aggarwal. The final deliverable was a Quarto/revealjs presentation.

## What we did

- Explored a housing dataset of 1,734 sales with 16 features, derived from the Saratoga Housing Data. Price was right-skewed, and living area, bathrooms and land value were the most correlated with it.
- Checked regression assumptions (linearity, normality, homoskedasticity, independence) and engineered features. These included log transforms of price, living area, lot size and land value, layout ratios (`bath_per_bed`, `area_per_room`, `coverage`), land-intensity ratios, 1–99% winsorisation and dummy variables.
- Compared three models: a baseline MLR, an extended linear model and a **forward stepwise AIC** model.
- **My part:** presenting the final model equation, interpreting its coefficients, and validating the model with 10-fold cross-validation (`caret`).

## Tech

R · Quarto (revealjs) · tidyverse · fastDummies · broom · caret · GGally/ggcorrplot · renv

## Results

| Model | Adjusted R² |
|---|---|
| Baseline MLR | ≈ 0.51 |
| Extended linear model | ≈ 0.59 |
| **Stepwise AIC (final)** | **≈ 0.60**, RMSE ≈ 0.28 on log(Price) |

Living area was the main driver of price (elasticity ≈ 0.87). Waterfront location added a large premium, while age had a small negative effect.

## Files

- `presentation.qmd` / `presentation.html`: slide deck source and rendered output
- `renv.lock`: R package versions

The dataset (`housing-prices-ge19.txt`) is not included. To re-render, place it in `../data/` relative to the `.qmd`.
