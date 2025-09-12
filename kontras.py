import cv2
import numpy as np
from matplotlib import pyplot as plt

# Baca gambar
img = cv2.imread("images/kucing.jpg")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Konversi ke grayscale
gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

# Normalisasi untuk kontras (0-255)
kontras = cv2.normalize(gray, None, alpha=0, beta=255, norm_type=cv2.NORM_MINMAX)

# Tampilkan hasil
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale Original")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(kontras, cmap="gray")
plt.title("Grayscale dengan Kontras (normalize)")
plt.axis("off")

plt.show()
