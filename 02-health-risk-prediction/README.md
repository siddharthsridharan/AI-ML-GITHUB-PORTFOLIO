# Chest X-ray Image Classification

Train a small convolutional neural network (CNN) on public X-ray images, then test whether its results hold up on new ones.

> **Status: working demo.** It runs locally and has not been deployed.
>
> **For education only.** This is not a medical tool. It cannot diagnose anyone or estimate a person's risk of disease.
>
> This is a new project with public data. Its results are separate from Siddharth's 2024 academic project on medical images.

![Results page comparing validation and test images](docs/images/results.png)

## Problem

A model can look excellent during development and still fail on new data. This project measures that gap. It sorts tiny chest X-ray images into two groups, **normal** and **pneumonia**, using labels from a public dataset.

## Results

Every choice was made with 516 validation images. The 624 test images were scored only after the design was final.

| Model | Validation balanced accuracy | Test balanced accuracy | Test false alarms (of 234) | Test pneumonia missed (of 390) |
|---|---:|---:|---:|---:|
| Always answer "pneumonia" | 0.500 | 0.500 | 234 | 0 |
| Logistic regression | 0.953 | **0.830** | **73** | 11 |
| CNN, run 1 (shown in the dashboard) | 0.956 | 0.813 | 84 | 6 |
| CNN, range over 5 runs | 0.951–0.961 | 0.805–0.826 | 78–87 | **6–7** |

- **The score drops sharply on the test images.** The CNN still finds 98% of pneumonia images but wrongly flags 36% of normal ones.
- **The CNN did not beat the simple model overall.** It missed fewer pneumonia images but raised more false alarms.
- **The model can be very sure and wrong.** In 39 of its 84 false alarms, the score was above 0.9.

**Balanced accuracy** is the average share of each group that is recognised. Plain accuracy would be misleading here: always answering "pneumonia" gives 62.5% on the test images.

## Features

- Checks the downloaded file and removes repeated images
- Trains the CNN five times to see how much luck matters
- Explains each layer and shows the training history
- Lets you try images from the public test set
- Shows the model's mistakes, largest first

## How it works

```mermaid
flowchart TD
    A[PneumoniaMNIST] --> B[Check file, scale pixels, remove copies]
    B --> C[4,690 training images]
    B --> D[516 validation images]
    B --> E[624 test images]
    C --> F[Train CNN and logistic regression]
    D --> G[Choose when to stop]
    F --> G
    G --> H[Final test]
    E --> H
    H --> I[Streamlit dashboard]
```

| CNN step | Purpose |
|---|---|
| Convolution (16, then 32 filters) with ReLU | Find small patterns anywhere in the image |
| Max pooling after each convolution | Shrink the image and keep the strongest signals |
| Dropout (30%) | Reduce overfitting |
| Dense layer with softmax | Give one score per group |

The network learns 7,938 values. More detail: [methodology](docs/methodology.md) and [model card](reports/model_card.md).

## Tech stack

- **Deep learning:** TensorFlow, Keras
- **Baseline and metrics:** scikit-learn, NumPy
- **Dashboard:** Streamlit, Plotly
- **Quality:** pytest, Ruff, GitHub Actions

## Set up

Requires Python 3.12 or newer. These commands are for Windows PowerShell; on macOS or Linux, activate with `source .venv/bin/activate`.

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
pip install --no-deps -e .
python scripts/download_data.py
python scripts/train.py      # about 3 minutes on a laptop, no GPU needed
python scripts/evaluate.py
```

Training gives the same result each time on one computer. Figures may differ slightly on another.

## Run

```powershell
# Dashboard at http://localhost:8501
streamlit run frontend/streamlit_app.py
```

## Test

```powershell
pytest
ruff check .
```

## Limitations

- The images are only 28 x 28 pixels. Much of the detail in a real X-ray is lost.
- The images come from children at one medical centre, so results may not apply to anyone else.
- The dataset file has no patient IDs. Images of one patient could be in both training and validation, which would make validation look too good.
- The cause of the test drop has not been proven. See [methodology](docs/methodology.md#why-is-the-test-score-lower) for possible reasons.
- The score is not the chance that someone is ill.
- The dashboard does not accept uploads, so nobody can mistake it for a health check.

## Next steps

- Use the original images, keeping each patient in one group only
- Compare the 28-pixel images with the larger 64-pixel version
- Set the decision threshold on validation images, then check it on a new test set

## Data and license

Data: [PneumoniaMNIST](https://medmnist.com/) from MedMNIST v2, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). It is downloaded, not included. See [data/README.md](data/README.md) for citations.

Code: [MIT](LICENSE).
