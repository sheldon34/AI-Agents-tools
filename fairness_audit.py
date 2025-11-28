
import matplotlib.pyplot as plt
import numpy as np
from aif360.datasets import CompasDataset
from aif360.metrics import BinaryLabelDatasetMetric, ClassificationMetric
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score

def run_fairness_audit():
    """
    Performs a fairness audit on the COMPAS dataset.
    """
    # Load the COMPAS dataset
    dataset_orig = CompasDataset()

    # Define privileged and unprivileged groups
    privileged_groups = [{'race': 1}]
    unprivileged_groups = [{'race': 0}]

    # 1. BIAS IN THE DATASET
    metric_orig = BinaryLabelDatasetMetric(dataset_orig,
                                           unprivileged_groups=unprivileged_groups,
                                           privileged_groups=privileged_groups)

    print("Step 1: Bias metrics for the original dataset")
    print("=" * 50)
    print(f"Disparate Impact: {metric_orig.disparate_impact():.4f}")
    print(f"Statistical Parity Difference: {metric_orig.statistical_parity_difference():.4f}")
    print()

    # Split the dataset
    dataset_orig_train, dataset_orig_test = dataset_orig.split([0.7], shuffle=True)

    # 2. TRAIN A CLASSIFIER
    print("Step 2: Training a Logistic Regression classifier")
    print("=" * 50)

    # Preprocessing
    scaler = StandardScaler()
    dataset_orig_train.features = scaler.fit_transform(dataset_orig_train.features)
    dataset_orig_test.features = scaler.transform(dataset_orig_test.features)

    X_train = dataset_orig_train.features
    y_train = dataset_orig_train.labels.ravel()

    # Train the model
    lmod = LogisticRegression()
    lmod.fit(X_train, y_train)

    print("Classifier trained successfully.")
    print()

    # 3. BIAS IN THE MODEL'S PREDICTIONS
    print("Step 3: Bias metrics for the classifier's predictions")
    print("=" * 50)
    
    # Get predictions on the test set
    dataset_orig_test_pred = dataset_orig_test.copy(deepcopy=True)
    X_test = dataset_orig_test.features
    y_test = dataset_orig_test.labels.ravel()
    y_pred = lmod.predict(X_test)
    dataset_orig_test_pred.labels = y_pred.reshape(-1,1)

    # Calculate accuracy
    accuracy = accuracy_score(y_true=y_test, y_pred=y_pred)
    print(f"Accuracy: {accuracy:.4f}")

    # Calculate fairness metrics
    metric_pred = ClassificationMetric(dataset_orig_test,
                                       dataset_orig_test_pred,
                                       unprivileged_groups=unprivileged_groups,
                                       privileged_groups=privileged_groups)

    print(f"Equal Opportunity Difference: {metric_pred.equal_opportunity_difference():.4f}")
    print(f"Average Odds Difference: {metric_pred.average_odds_difference():.4f}")
    print()

    # 4. GENERATE VISUALIZATIONS
    print("Step 4: Generating visualizations")
    print("=" * 50)

    # Data for plotting
    metrics = ['Disparate Impact', 'Statistical Parity Difference', 'Equal Opportunity Difference', 'Average Odds Difference']
    values = [metric_orig.disparate_impact(), metric_orig.statistical_parity_difference(), metric_pred.equal_opportunity_difference(), metric_pred.average_odds_difference()]

    fig, ax = plt.subplots()
    y_pos = np.arange(len(metrics))
    ax.barh(y_pos, values, align='center')
    ax.set_yticks(y_pos)
    ax.set_yticklabels(metrics)
    ax.invert_yaxis()  # labels read top-to-bottom
    ax.set_xlabel('Metric Value')
    ax.set_title('Fairness Metrics for COMPAS Dataset')
    
    # Add a horizontal line at 0 for reference
    plt.axvline(x=0, color='r', linestyle='--')
    
    plt.savefig('fairness_metrics.png')
    print("Chart saved to fairness_metrics.png")
    print()
    
if __name__ == "__main__":
    run_fairness_audit()
