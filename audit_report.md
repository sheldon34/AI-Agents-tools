
# COMPAS Dataset Fairness Audit Report

## Introduction

This report summarizes the findings of a fairness audit conducted on the COMPAS recidivism dataset. The purpose of this analysis was to identify and quantify racial bias in the dataset and in a predictive model trained on it. The audit was performed using Python and the AI Fairness 360 (AIF360) toolkit. The protected attribute analyzed was race, with non-Caucasian individuals considered the unprivileged group.

## Findings

The audit revealed evidence of bias against the unprivileged group, both in the original dataset and in the predictions of a logistic regression model.

### Dataset Bias

-   **Disparate Impact:** The disparate impact score was 0.84. A score below 1.0 indicates that the privileged group is more likely to receive the favorable outcome (in this case, not being flagged as high-risk for recidivism).
-   **Statistical Parity Difference:** The statistical parity difference was -0.097, showing that the unprivileged group has a higher proportion of negative outcomes.

### Model Bias

A logistic regression classifier trained on the dataset achieved an accuracy of 64.2%, but also exhibited significant bias:

-   **Equal Opportunity Difference:** This metric was -0.177, indicating that the model has a higher true positive rate for the privileged group.
-   **Average Odds Difference:** This metric was -0.225, further highlighting that the model's predictions are not fair across the two groups.

The generated visualization, `fairness_metrics.png`, clearly illustrates these disparities.

## Remediation Steps

To mitigate the identified biases, the following steps are recommended:

1.  **Pre-processing:** Employ data re-sampling techniques to create a more balanced dataset before training. This could involve over-sampling the unprivileged group or under-sampling the privileged group.
2.  **In-processing:** Utilize fairness-aware machine learning algorithms during model training. These algorithms can be optimized for both accuracy and fairness, reducing the model's tendency to perpetuate the biases present in the data.
3.  **Post-processing:** Apply techniques like calibrated equalized odds, which adjusts the model's predictions to achieve fairness.

## Conclusion

This audit underscores the importance of proactively identifying and mitigating bias in AI systems. Relying on biased data and models can perpetuate and amplify societal inequalities.

