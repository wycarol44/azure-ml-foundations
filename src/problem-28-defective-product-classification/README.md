# Problem 28 — Defective Product Classification

## 1. Project Overview

This project uses Microsoft Azure Custom Vision to classify steel surface defects using the NEU Surface Defect Database.

The goal is to build an image-classification model that can identify six types of surface defects and evaluate its performance on previously unseen images.

**Business Scenario:**

A steel manufacturing company wants to automate part of its surface inspection process. A computer vision model can help identify potential defects, reduce manual inspection workload, and support quality control decisions.

This project is an educational prototype, not a production-ready inspection system.

## 2. Dataset

**Dataset:** NEU Surface Defect Database

**Source:** [Kaggle — NEU Surface Defect Database](https://www.kaggle.com/datasets/kaustubhdikshit/neu-surface-defect-database)

The dataset contains 1,800 grayscale images divided into six defect categories, with 300 images per category.

### Defect Categories

| Label | Description |
|---|---|
| crazing | Fine network-like cracks |
| inclusion | Foreign particles embedded in the surface |
| patches | Irregular surface patches or discoloration |
| pitted_surface | Small pits or cavities |
| rolled-in_scale | Oxide scale pressed into the steel |
| scratches | Linear scratch marks |

### Dataset Split

The recommended split is:

| Subset | Percentage | Images |
|---|---:|---:|
| Training | 70% | 1,260 |
| Validation | 15% | 270 |
| Testing | 15% | 270 |
| **Total** | **100%** | **1,800** |

A fixed random seed (42) should be used to ensure reproducibility.

Test images must remain separate from the training process.

## 3. Technologies

- Microsoft Azure Custom Vision
- Python 3
- Pandas
- Scikit-learn
- Matplotlib
- Seaborn

## 4. Project Configuration

| Setting | Value |
|---|---|
| Project Name | NEU-Steel-Defect-Classification |
| Project Type | Classification |
| Classification Type | Multiclass |
| Number of Classes | 6 |
| Training Method | Quick Training (if available) |

Each image should have exactly one defect label.

## 5. Project Structure

```text
problem-28-defective-product-classification/
│
├── dataset/
│   ├── train/
│   │   ├── crazing/
│   │   ├── inclusion/
│   │   ├── patches/
│   │   ├── pitted_surface/
│   │   ├── rolled-in_scale/
│   │   └── scratches/
│   │
│   ├── validation/
│   └── test/
│
├── results/
│   ├── performance_metrics.csv
│   ├── test_predictions.csv
│   └── confusion_matrix.png
│
├── screenshots/
│   ├── project_configuration.png
│   ├── uploaded_images.png
│   └── training_performance.png
│
├── evaluate.py
└── README.md
```

## 6. Implementation Steps

### Step 1 — Dataset Preparation

1. Download the dataset from Kaggle.
2. Extract the image files.
3. Identify the six defect categories.
4. Split the images into training, validation, and testing subsets.
5. Check for duplicate images and incorrect labels.

### Step 2 — Custom Vision Project

1. Open [Azure Custom Vision](https://www.customvision.ai/).
2. Create a new image-classification project.
3. Select Multiclass classification.
4. Create six defect tags.
5. Upload training images and assign their corresponding tags.

### Step 3 — Model Training

1. Start a training iteration.
2. Wait for training to complete.
3. Record the training iteration.
4. Review the performance metrics.

### Step 4 — Model Evaluation

Evaluate the