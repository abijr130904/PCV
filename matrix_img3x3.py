import numpy as np
import matplotlib.pyplot as plt

# Membuat matrix 3x3 dengan RGB
matrix_rgb = np.array([
    [[255, 0, 0], [0, 255, 0], [0, 0, 255]],      # Baris 1: merah, hijau, biru
    [[255, 255, 0], [0, 255, 255], [255, 0, 255]], # Baris 2: kuning, cyan, magenta
    [[128, 128, 128], [255, 128, 0], [0, 128, 255]] # Baris 3: abu-abu, oranye, biru muda
], dtype=np.uint8)

# Menampilkan matrix RGB sebagai gambar
plt.imshow(matrix_rgb)
plt.title("Matrix 3x3 RGB")
plt.axis('off')
plt.show()
