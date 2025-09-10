import cv2
import numpy as np
import matplotlib.pyplot as plt

# Baca gambar
image = cv2.imread('images/kucing.jpg')
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# Clipping ke range [100,200]
clipped = np.clip(image_rgb, 100, 200)

# Negatif image
negatif = 255 - image_rgb


# Tampilkan semua
plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(image_rgb)
plt.title("Original")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(clipped)
plt.title("Clipping [100-200]")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(negatif)
plt.title("Negatif")
plt.axis("off")

plt.tight_layout()
plt.show()
