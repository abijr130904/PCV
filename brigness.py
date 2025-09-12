import cv2
import numpy as np
from matplotlib import pyplot as plt

# Baca gambar
img = cv2.imread("images/kucing.jpg")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

value = 50  

tambah = cv2.add(gray, value)
kurangi = cv2.subtract(gray, value)

# Tampilkan hasil
plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
plt.imshow(img)
plt.title("Original")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(tambah, cmap="gray")
plt.title("Lebih Terang (Lightness)")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(kurangi, cmap="gray")
plt.title("Lebih Gelap (Darkness)")
plt.axis("off")

plt.show()
