# Data

This project uses the 28 x 28 version of **PneumoniaMNIST**. Run `python scripts/download_data.py` to save it in `raw/`. The script checks that the file is the exact version used here. Git ignores the download.

| Group | Normal | Pneumonia | Total used | Exact copies removed |
|---|---:|---:|---:|---:|
| Training | 1,213 | 3,477 | 4,690 | 18 |
| Validation | 135 | 381 | 516 | 8 |
| Test | 234 | 390 | 624 | 0 |

All 8 validation copies were also in training. The test set has 3 repeated images of its own. They were kept so that results can be compared with other work, and none of them appear in training or validation.

Labels: `0` is normal and `1` is pneumonia.

## Citations

- Yang, J. et al. (2023). [MedMNIST v2: A large-scale lightweight benchmark for 2D and 3D biomedical image classification](https://doi.org/10.1038/s41597-022-01721-8). *Scientific Data*, 10, 41.
- Kermany, D. S. et al. (2018). [Identifying medical diagnoses and treatable diseases by image-based deep learning](https://doi.org/10.1016/j.cell.2018.02.010). *Cell*, 172(5), 1122–1131.

License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). This project scales the pixels and removes exact copies.
