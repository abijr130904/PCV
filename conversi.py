import cv2
from matplotlib import pyplot as plt
import pandas as pd
import numpy as np

img_rgb = cv2.imread("images/kucing.jpg")
# Konversi ke Grayscale
gray = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)

# Konversi grayscale dengan bobot = R=0.5, G=0.1, B=0.1
gray_custom = np.dot(img_rgb[...,:3], [0.1, 0.85, 0.05]).astype(np.uint8)


plt.figure(figsize=(10,10))
plt.subplot(1,3,1)
plt.imshow(cv2.cvtColor(img_rgb, cv2.COLOR_BGR2RGB))
plt.title("Original")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(gray, cmap="gray")
plt.title("Grayscale")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(gray_custom, cmap="gray")
plt.title("Grayscale Custom")
plt.axis("off")

plt.show()

# Tampilkan array nilai pixel
print("Nilai pixel RGB:")
print(img_rgb)
print("Nilai pixel Grayscale:")
print(gray)

# Simpan ke Excel dengan 2 sheet
with pd.ExcelWriter("pixel_values.xlsx") as writer:
    # RGB (R, G, B jadi kolom)
    pd.DataFrame(
        img_rgb.reshape(-1, img_rgb.shape[-1]),
        columns=["R", "G", "B"]
    ).to_excel(writer, sheet_name="RGB", index=False)

    # Grayscale (satu kolom saja)
    pd.DataFrame(
        gray.reshape(-1),
        columns=["Gray"]
    ).to_excel(writer, sheet_name="Grayscale", index=False)

print("Array RGB & Grayscale berhasil disimpan ke pixel_values.xlsx")