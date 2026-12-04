# Cell Image Classification (DATA3888)

Binary classification of cell image patches: **CD4+ T cells (immune)** vs. **invasive tumour** cells, using 1,000 images per class.

## What I did

- Resized each image to 64×64 and extracted a **3D colour histogram** (8×8×8 bins = 512 features) with OpenCV.
- Standardised the features and held out a stratified 20% test set.
- Compared **Logistic Regression**, **Random Forest** and **XGBoost** with 5-fold cross-validation on accuracy and **sensitivity** (recall for tumour). Sensitivity was the selection metric because missing a tumour cell costs more than a false alarm.
- Refit the best model and reported accuracy, a classification report and a confusion matrix on the unseen test set.

## Tech

Python · OpenCV · NumPy · scikit-learn · XGBoost

## Running

The image data was supplied by the course and is not included. Put the `CD4+_T_Cells/` and `Invasive_Tumor/` folders next to `model.py`, then:

```bash
pip install opencv-python numpy scikit-learn xgboost
python model.py
```

The script prints cross-validation scores for each model, the selected model and its test-set metrics.
