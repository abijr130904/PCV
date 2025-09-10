import cv2
import matplotlib.pyplot as plt

# Membaca gambar
img = cv2.imread('images/kucing.jpg')  # Membaca gambar
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  # Konversi dari BGR ke RGB agar matplotlib menampilkan warna benar

# Horizontal flip
horizontal_flip = cv2.flip(img, 1)  # 1 = horizontal
# Vertical flip
vertical_flip = cv2.flip(img, 0)    # 0 = vertical

# Menampilkan gambar
plt.figure(figsize=(12, 6))

plt.subplot(1, 3, 1)
plt.imshow(img)
plt.title('Asli')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(horizontal_flip)
plt.title('Horizontal Flip')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(vertical_flip)
plt.title('Vertical Flip')
plt.axis('off')

plt.show()
