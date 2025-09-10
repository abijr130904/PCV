import cv2
import matplotlib.pyplot as plt

# Baca citra
img = cv2.imread('images/kucing.jpg')
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Ukuran crop tetap
crop_width = 300
crop_height = 300

# Koordinat
x = 180 
y = 180 
# Pastikan crop tidak keluar dari ukuran citra
x = max(0, min(x, img.shape[1]-crop_width))
y = max(0, min(y, img.shape[0]-crop_height))

# Lakukan cropping
cropped_img = img[y:y+crop_height, x:x+crop_width]

# Tampilkan hasil
plt.figure(figsize=(10,5))

plt.subplot(1,2,1)
plt.imshow(img)
plt.title("Citra Asli")
plt.axis("off")

plt.subplot(1,2,2)
plt.imshow(cropped_img)
plt.title(f"Citra Crop ({crop_width}x{crop_height})")
plt.axis("off")

plt.show()
