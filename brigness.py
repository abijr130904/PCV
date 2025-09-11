import cv2
import numpy as np
from matplotlib import pyplot as plt

# Baca gambar
img = cv2.imread("images/kucing.jpg")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)


value = 50  

# Tambah brightness
tambah = cv2.convertScaleAbs(img,beta=value)

# Kurangi brightness
kurangi = cv2.convertScaleAbs(img, beta=-value)

# Tampilkan hasil
plt.figure(figsize=(15,5))

plt.subplot(1,3,1)
plt.imshow(img)
plt.title("Original")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(tambah)
plt.title("Lebih Terang Brigness")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(kurangi)
plt.title("Lebih Gelap Darkness")
plt.axis("off")

plt.show()
