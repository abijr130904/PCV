import cv2
from matplotlib import pyplot as plt
import numpy as np

# Baca gambar
img_rgb = cv2.imread("images/kucing.jpg")

# Metode bawaan OpenCV (Grayscale)
gray_cv = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)

# Metode Average
gray_avg = np.mean(img_rgb, axis=2).astype(np.uint8)

# Metode Lightness (ambil min & max tiap pixel)
gray_lightness = ((np.max(img_rgb, axis=2) + np.min(img_rgb, axis=2)) / 2).astype(np.uint8)

# Metode Luminance (bobot R=0.299, G=0.587, B=0.114)
gray_luminance = np.dot(img_rgb[...,:3], [0.114, 0.587, 0.299]).astype(np.uint8)

# Tampilkan gambar
plt.figure(figsize=(20,12))

plt.subplot(2,3,1)
plt.imshow(cv2.cvtColor(img_rgb, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

plt.subplot(2,3,2)
plt.imshow(gray_cv, cmap="gray")
plt.title("Grayscale OpenCV")
plt.axis("off")

plt.subplot(2,3,3)
plt.imshow(gray_avg, cmap="gray")
plt.title("Average Method")
plt.axis("off")

plt.subplot(2,3,4)
plt.imshow(gray_lightness, cmap="gray")
plt.title("Lightness Method")
plt.axis("off")

plt.subplot(2,3,5)
plt.imshow(gray_luminance, cmap="gray")
plt.title("Luminance Method")
plt.axis("off")

plt.show()
