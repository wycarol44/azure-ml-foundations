import pandas as pd
from sklearn.metrics import (
    classification_report,
    confusion_matrix
)
import matplotlib.pyplot as plt
import seaborn as sns

# Replace these examples with your actual predictions
data = {
    "actual": [
        "crazing",
        "inclusion",
        "scratches",
        "patches",
        "pitted_surface",
        "rolled-in_scale"
    ],
    "predicted": [
        "crazing",
        "patches",
        "scratches",
        "patches",
        "pitted_surface",
        "rolled-in_scale"
    ]
}

df = pd.DataFrame(data)

# Classification metrics
print(
    classification_report(
        df["actual"],
        df["predicted"],
        zero_division=0
    )
)

# Confusion matrix
labels = sorted(df["actual"].unique())

cm = confusion_matrix(
    df["actual"],
    df["predicted"],
    labels=labels
)

sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    xticklabels=labels,
    yticklabels=labels
)

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Steel Defect Classification")
plt.tight_layout()
plt.show()