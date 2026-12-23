# Geometric and spatial operations

Practice with histograms, equalisation, resizing, translation, rotation, noise, blurring, Sobel filters and Otsu thresholding.

**More:** https://m-abdullah-ab.vercel.app/notebooks

![Saved output of the notebook](output.png)

## Run it

```sh
pip install -r requirements.txt jupyter
jupyter notebook Geometric_Operation_and_Spatial_Operation.ipynb
```

Tests: `pip install pytest ipykernel nbclient`, then `pytest`. They run the notebook's code cells and check the results.

## Input image

`cat.jpeg` is `skimage.data.chelsea()` from [scikit-image](https://scikit-image.org/), a photo of a cat by Stefan van der Walt, released as CC0. It replaces the original input, which was not in the repo.

## Limits

- Rotation keeps the original canvas size, so the corners are cut off.
- Tried on this one image only.
