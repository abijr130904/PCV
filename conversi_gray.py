import cv2
from matplotlib import pyplot as plt
import numpy as np

# Baca gambar
img = cv2.imread("images/mawar.jpg")
height, width, channels = img.shape

# Buat array kosong untuk setiap metode
gray_manual = np.zeros((height, width), dtype=np.uint8)
gray_avg = np.zeros((height, width), dtype=np.uint8)
gray_lightness = np.zeros((height, width), dtype=np.uint8)
gray_luminance = np.zeros((height, width), dtype=np.uint8)

# Loop per pixel
for i in range(height):
    for j in range(width):
        B = img[i, j, 0]
        G = img[i, j, 1]
        R = img[i, j, 2]

        # Grayscale manual (setara OpenCV)
        gray_manual[i, j] = int(0.299*R + 0.587*G + 0.114*B)

        # Average
        gray_avg[i, j] = int((R + G + B) / 3)

        # Lightness
        gray_lightness[i, j] = int((max(R, G, B) + min(R, G, B)) / 2)

        # Luminance
        gray_luminance[i, j] = int(0.299*R + 0.587*G + 0.114*B)

# Tampilkan gambar
plt.figure(figsize=(20,12))

plt.subplot(2,3,1)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

plt.subplot(2,3,2)
plt.imshow(gray_manual, cmap="gray")
plt.title("Grayscale Manual")
plt.axis("off")

plt.subplot(2,3,3)
plt.imshow(gray_avg, cmap="gray")
plt.title("Average")
plt.axis("off")

plt.subplot(2,3,4)
plt.imshow(gray_lightness, cmap="gray")
plt.title("Lightness")
plt.axis("off")

plt.subplot(2,3,5)
plt.imshow(gray_luminance, cmap="gray")
plt.title("Luminance")
plt.axis("off")

# Histogram grayscale
plt.subplot(2,3,6)
plt.hist(gray_luminance.ravel(), 256, [0,256])
plt.title('Histogram Luminance')
plt.xlabel('Intensitas')
plt.ylabel('Jumlah Pixel')

plt.show()
