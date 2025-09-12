import cv2
import numpy as np
import matplotlib.pyplot as plt

# Membaca gambar
img = cv2.imread('images/kucing.jpg')

img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Matriks translasi
tx = 50 
ty = 30
M = np.float32([[1, 0, tx],
                [0, 1, ty]])

# Melakukan translasi
translated_img = cv2.warpAffine(img, M, (img.shape[1], img.shape[0]))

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
