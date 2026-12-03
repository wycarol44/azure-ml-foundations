
import matplotlib.pyplot as plt

# Lower error rate means better OCR quality.
for metric in ["CER", "WER"]:

    pivot = df.pivot(
        index="Condition",
        columns="Preprocessing",
        values=metric
    )

    pivot.columns = [
        "Raw OCR" if x is False else "Preprocessed OCR"
        for x in pivot.columns
    ]

    ax = pivot.plot(
        kind="bar",
        figsize=(10, 5),
        rot=25
    )

    ax.set_title(f"OCR {metric} Comparison")
    ax.set_ylabel(metric)
    ax.set_xlabel("Document Condition")
    ax.legend(title="OCR Method")

    plt.tight_layout()

    plt.savefig(
        f"outputs/{metric.lower()}_comparison.png"
    )

    plt.show()
