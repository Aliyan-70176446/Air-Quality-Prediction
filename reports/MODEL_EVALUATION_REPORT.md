# Model Evaluation Report

Dataset: 5,000 rows, 10 columns; target `Air Quality` with four categories. A stratified 80/20 train-test split and 5-fold stratified cross-validation were used. Models were compared using mean macro F1.

| Model | Mean CV Accuracy | Mean CV Macro F1 |
|---|---:|---:|
| Dummy baseline | 0.4000 | 0.1429 |
| Logistic Regression | 0.9383 | 0.9120 |
| Decision Tree | 0.9102 | 0.8710 |
| Random Forest | 0.9530 | 0.9302 |
| Extra Trees | 0.9575 | 0.9372 |

Selected model: **Extra Trees**. Held-out test accuracy: **0.9530**; macro precision: **0.9356**; macro recall: **0.9265**; macro F1: **0.9308**.

These results apply to the supplied dataset and fixed split. They do not guarantee performance in other cities, seasons, sensors, or measurement systems. This is not an official air-quality monitor.
