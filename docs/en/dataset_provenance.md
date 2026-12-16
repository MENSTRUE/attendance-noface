# Dataset Provenance & Audit

## 1. Original Sources & Links
This repository intentionally excludes a raw `datasets/` folder to keep Git history lightweight and respect upstream dataset licenses. All training and evaluation metrics derive from two sources audited in `reports/dataset_audit.json` and `reports/auxiliary_sources_audit.json`:

1. **Primary Supervised Corpus — CrowdHuman (`crowdhuman_yolo_15k`):**
   - **Original Benchmark & Publication:** Shao et al. (2018), *CrowdHuman: A Benchmark for Detecting Human in a Crowd* — [https://www.crowdhuman.org/](https://www.crowdhuman.org/) (arXiv: [https://arxiv.org/abs/1805.00123](https://arxiv.org/abs/1805.00123)).
   - **Kaggle Dataset Package Used:** `wafabila/day-61-dataset` (`https://www.kaggle.com/datasets/wafabila/day-61-dataset`), internal path `/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface/crowdhuman_yolo_15k`.
   - **Discovered Volume:** `30,000` image files (`.jpg/.png`) and `15,000` YOLO `.txt` annotation files (`30,000` matching stem pairs).
2. **Auxiliary Unlabeled Audit Corpus — DataCluster Crowd HD (`datacluster_crowd_hd_3k`):**
   - **Kaggle Path:** `/kaggle/input/datasets/wafabila/day-61-dataset/day61_attendance_noface/datacluster_crowd_hd_3k`.
   - **Discovered Volume:** `100` high-resolution crowd images without unified YOLO `.txt` annotations (`label_txt_count: 0`).
   - **Usage Status:** **Excluded from supervised training** (`used_for_supervised_training: false`) to avoid mixing unlabeled images into model weights.

## 2. Dataset Licensing & Attribution
- **CrowdHuman:** Provided by Megvii Research for **academic research and non-commercial use**. Users retraining or redistributing raw images must comply with the license terms at [crowdhuman.org](https://www.crowdhuman.org/).
- **Derived Repository Artifacts:** Only aggregate audit statistics (`reports/dataset_audit.json`), MD5 hash manifests without raw pixels (`reports/split_manifest.csv`), aggregate plots (`assets/plots/`), and trained model weights (`models/`) are stored in GitHub.

## 3. How to Re-Acquire the Dataset
1. **Via Kaggle CLI (Matches Notebook Lineage):**
   ```powershell
   pip install kaggle
   kaggle datasets download -d wafabila/day-61-dataset -p D:\datasets\day61 --unzip
   ```
2. **Via Official CrowdHuman Portal:**
   - Visit [https://www.crowdhuman.org/](https://www.crowdhuman.org/), download `CrowdHuman_train01.zip` through `CrowdHuman_val.zip` along with `annotation_train.odgt` and `annotation_val.odgt`, and convert person boxes to single-class YOLO format (`0 xc yc w h`).

## 4. Quantitative Audit Summary (`2,500` Clean Samples)
- **Deduplication:** Binary MD5 hashing across `2,500` sampled pairs confirmed `0` exact duplicates and `0` corrupt/empty files.
- **Target Box Density:** Mean **`6.87`** persons/image, Median **`6.0`** persons/image, Max **`20`** persons/image.
- **Density Band Distribution:** `medium_6_15` (`1,502` images / `60.08%`), `small_1_5` (`966` images / `38.64%`), `large_16_plus` (`32` images / `1.28%`).
