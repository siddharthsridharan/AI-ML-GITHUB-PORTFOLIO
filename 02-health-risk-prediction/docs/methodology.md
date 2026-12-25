# Methodology

## Steps

1. Scale pixels from 0–255 to 0–1.
2. Remove exact copies within training, and validation images that are also in training.
3. Train the CNN with Adam and cross-entropy loss. Give both groups equal total weight, because pneumonia images are more common.
4. Stop when validation loss has not improved for 5 epochs, and keep the best version.
5. Repeat with five random starting points.
6. Score the finished models on the test images with a threshold of 0.5.

The CNN design was set in advance. No other designs were tried, and the design was not changed after seeing the test results.

The models were trained again once after the first test, only to make training repeatable. The settings stayed the same. The CNN's test range moved from 0.813–0.828 to 0.805–0.826, and the results shown are from the second training.

## Baselines

- **Always "pneumonia"** shows what a useless model would score.
- **Logistic regression** treats each pixel as a separate number and ignores its position. It shows whether convolution adds anything.

## Why is the test score lower?

The cause has not been proven. Possible reasons are:

- **Different sources for each group.** MedMNIST made its training and validation groups by splitting one source set. Its test group is a separate source set.
- **Shared patients.** Training and validation may contain images of the same patient. The file has no patient IDs to check this.
- **Different framing or exposure.** One of the worst false alarms, test image 166, is a small X-ray inside a black frame.

Moving the threshold until the test score improves would hide the problem, because the test images would then be part of the design. A fair fix needs new test images.

## Classification is not risk prediction

The model compares an image with labels given to similar images. It does not predict whether a person will become ill. That would need health records followed over time.
