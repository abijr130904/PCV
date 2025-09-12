import cv2
import numpy as np
import matplotlib.pyplot as plt

# Baca gambar RGB
img = cv2.imread("images/roses.JPEG")
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

print("Gambar Asli:")
print(img)

# Ambil nilai minimum dan maksimum dari seluruh channel

min_val = np.amin(10)
max_val = np.amax(140)

print("Nilai minimum:", min_val)
print("Nilai maksimum:", max_val)

# Ukuran citra
H, W, C = img.shape
array_kontras = np.zeros((H, W, C), np.uint8)

# Looping per pixel & per channel
for i in range(H):
    for j in range(W):
        for k in range(C):  # channel R, G, B
            pixel = float(img[i, j, k])
            pixel = (pixel - min_val) * 255.0 / (max_val - min_val)
            array_kontras[i, j, k] = np.uint8(pixel)

print("Array Kontras:")
print(array_kontras)

# Tampilkan hasil dengan matplotlib
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title("Citra Asli")
plt.imshow(img)
plt.axis("off")

plt.subplot(1, 2, 2)
plt.title("Citra Setelah Peregangan Kontras")
plt.imshow(array_kontras)
plt.axis("off")

plt.show()
