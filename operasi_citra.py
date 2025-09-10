import cv2
import numpy as np
import matplotlib.pyplot as plt

# Baca gambar (grayscale)
image1 = cv2.imread('images/kucing.jpg', cv2.IMREAD_GRAYSCALE)
image2 = cv2.imread('images/kopi.jpg', cv2.IMREAD_GRAYSCALE)

# resize
img1 = cv2.resize(image1, (200, 200))
img2 = cv2.resize(image2, (200, 200))

# 1. Penjumlahan
add = cv2.add(img1, img2)   # Menambahkan pixel dan clip ke 255

# 2. Pengurangan
subtract = cv2.subtract(img1, img2)  # Mengurangi pixel dan clip ke 0

# 3. Perkalian (hasil bisa besar, perlu normalisasi)
multiply = img1 * img2

# 4. Pembagian (hindari pembagian 0)
img2_safe = img2.copy()
img2_safe[img2_safe == 0] = 1  
division = cv2.divide(img1, img2_safe)
division_normalized = cv2.normalize(division, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)

# fungsi tampilkan img banyak
def show_images(images, titles, cmap='gray'):
    plt.figure(figsize=(15, 5))
    for i in range(len(images)):
        plt.subplot(1, len(images), i + 1)
        plt.imshow(images[i], cmap=cmap)
        plt.title(titles[i])
        plt.axis('off')
    plt.tight_layout()
    plt.show()

# Tampilkan semua hasil
show_images(
    [img1, img2, add, subtract, multiply, division_normalized],
    ["Gambar 1", "Gambar 2", "Penjumlahan", "Pengurangan", "Perkalian", "Pembagian"]
)