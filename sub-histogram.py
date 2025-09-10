import cv2
import numpy as np
import matplotlib.pyplot as plt

# Baca citra grayscale
img = cv2.imread('images/kucing.jpg', 0)

# Threshold untuk membagi sub-histogram
th_dark = 85
th_medium = 170

# Fungsi sub-histogram equalization dengan threshold
def sub_hist_equalization_threshold(img, th_dark, th_medium):
    result = img.copy()

    # Sub-histogram gelap
    mask_dark = img <= th_dark
    if np.any(mask_dark):
        pixels = img[mask_dark]
        cdf = pixels.cumsum()
        cdf = ((cdf - cdf.min()) * th_dark / (cdf.max() - cdf.min()))
        result[mask_dark] = np.interp(pixels, pixels, cdf).astype(np.uint8)

    # Sub-histogram medium
    mask_med = (img > th_dark) & (img <= th_medium)
    if np.any(mask_med):
        pixels = img[mask_med]
        cdf = pixels.cumsum()
        cdf = ((cdf - cdf.min()) * (th_medium - th_dark) / (cdf.max() - cdf.min())) + th_dark
        result[mask_med] = np.interp(pixels, pixels, cdf).astype(np.uint8)

    # Sub-histogram terang
    mask_light = img > th_medium
    if np.any(mask_light):
        pixels = img[mask_light]
        cdf = pixels.cumsum()
        cdf = ((cdf - cdf.min()) * (255 - th_medium) / (cdf.max() - cdf.min())) + th_medium
        result[mask_light] = np.interp(pixels, pixels, cdf).astype(np.uint8)

    return result

# Terapkan sub-histogram equalization
sub_equalized = sub_hist_equalization_threshold(img, th_dark, th_medium)

# Tampilkan hasil
plt.figure(figsize=(12,6))

plt.subplot(2,2,1)
plt.imshow(img, cmap='gray')
plt.title("Asli (Grayscale)")
plt.axis("off")

plt.subplot(2,2,2)
plt.imshow(sub_equalized, cmap='gray')
plt.title("Sub-Histogram Equalization")
plt.axis("off")

plt.subplot(2,2,3)
plt.hist(img.ravel(), 256, [0,256])
plt.title("Histogram Asli")

plt.subplot(2,2,4)
plt.hist(sub_equalized.ravel(), 256, [0,256])
plt.title("Histogram Sub-Equalized")

plt.tight_layout()
plt.show()
