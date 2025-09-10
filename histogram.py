import cv2
import numpy as np
import matplotlib.pyplot as plt

# Membaca citra
img = cv2.imread('images/kopi.jpg')

# Konversi
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)


plt.figure(figsize=(20,5))

plt.subplot(2,2,1)
plt.imshow(gray, cmap='gray')
plt.title("grayscale")
plt.axis("off")

plt.subplot(2,2,2)
plt.imshow(rgb)
plt.title("rgb")
plt.axis("off")

# Histogram grayscale
plt.subplot(2,2,3)
plt.hist(gray.ravel(), 256, [0,256])
plt.title('Histogram Grayscale')
plt.xlabel('Intensitas')
plt.ylabel('Jumlah Pixel')

# Histogram untuk tiap channel RGB
color = ('b','g','r')
plt.subplot(2,2,4)
for i, col in enumerate(color):
    hist = cv2.calcHist([img], [i], None, [256], [0,256])
    plt.plot(hist, color=col)
    plt.xlim([0,256])
plt.title('Histogram Warna (RGB)')
plt.xlabel('Intensitas')
plt.ylabel('Jumlah Pixel')

plt.tight_layout()
plt.show()
