import cv2
import numpy as np
import matplotlib.pyplot as plt

# Membaca gambar
img = cv2.imread('images/kucing.jpg')

# Konversi BGR ke RGB agar warna benar saat ditampilkan
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Matriks translasi
tx = 50  # geser ke kanan sebanyak 50 piksel
ty = 30  # geser ke bawah sebanyak 30 piksel
M = np.float32([[1, 0, tx],
                [0, 1, ty]])

# Melakukan translasi
translated_img = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]))

# Menampilkan gambar asli dan hasil translasi
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.imshow(img)
plt.title('Asli')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(translated_img)
plt.title(f'Translasi (tx={tx}, ty={ty})')
plt.axis('off')

plt.show()
