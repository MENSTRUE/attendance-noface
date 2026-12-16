# Assets — Visual Evidence & Diagrams

All visual assets in this directory are genuine outputs from model evaluation or live application execution:

| Relative Path | Type | Description |
|---|---|---|
| `assets/plots/01_dataset_overview.png` | Experiment Plot | Ground-truth person count histograms across splits and density band distribution |
| `assets/plots/02_validation_comparison.png` | Experiment Plot | Validation Count MAE and Within-±2 Persons Accuracy comparison across 3 models |
| `assets/plots/03_test_evaluation.png` | Experiment Plot | Held-out test predicted vs true scatter plot (`R²=0.823`) and signed error distribution |
| `assets/examples/test_privacy_counting_grid.png` | Model Output | Real held-out test predictions showing bounding boxes and 30% top-region Gaussian blur |
| `assets/screenshots/Screenshot 2026-12-16 215416.png` | Live App Screenshot | Verified local UI run on a lecture hall photo (`16 Attendees`, `large_16_plus`, `33.96 ms`, blur ON) |
| `assets/diagrams/inference_pipeline.mmd` | Architecture Diagram | Mermaid source for the end-to-end preprocessing, ONNX inference, and privacy-blur pipeline |
