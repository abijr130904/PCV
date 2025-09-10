import cv2
import numpy as np
import matplotlib.pyplot as plt

# Baca gambar
image = cv2.imread('images/noise.jpg')
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Clipping ke range [100,200]
clipped = np.clip(image_rgb, 20, 140)

# Tampilkan semua
plt.figure(figsize=(15, 5))

plt.subplot(1, 2, 1)
plt.imshow(image_rgb)
plt.title("Original")
plt.axis("off")


plt.subplot(1, 2, 2)
plt.imshow(clipped)
plt.title("Clipping [20-140]")
plt.axis("off")

plt.tight_layout()
plt.show()
