import cv2

img = cv2.imread('images/kucing.jpg')
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

crop_width, crop_height = 300, 300
x, y = 50, 50
dragging = False

def mouse_callback(event, mx, my, flags, param):
    global x, y, dragging
    if event == cv2.EVENT_LBUTTONDOWN:
        if x <= mx <= x+crop_width and y <= my <= y+crop_height:
            dragging = True
            param['offset_x'] = mx - x
            param['offset_y'] = my - y
    elif event == cv2.EVENT_MOUSEMOVE and dragging:
        x = mx - param['offset_x']
        y = my - param['offset_y']
        x = max(0, min(x, img.shape[1]-crop_width))
        y = max(0, min(y, img.shape[0]-crop_height))
    elif event == cv2.EVENT_LBUTTONUP:
        dragging = False

params = {}
cv2.namedWindow('Citra Crop')
cv2.setMouseCallback('Citra Crop', mouse_callback, params)

while True:
    cropped_img = img[y:y+crop_height, x:x+crop_width]
    img_with_box = img.copy()
    cv2.rectangle(img_with_box, (x, y), (x+crop_width, y+crop_height), (255, 0, 0), 2)
    
    cv2.imshow('Citra Crop', cv2.cvtColor(img_with_box, cv2.COLOR_RGB2BGR))
    cv2.imshow('Hasil Crop', cv2.cvtColor(cropped_img, cv2.COLOR_RGB2BGR))
    
    key = cv2.waitKey(20) & 0xFF
    if key == ord('q'):
        break
    # Cek jika window sudah ditutup manual
    if cv2.getWindowProperty('Citra Crop', cv2.WND_PROP_VISIBLE) < 1:
        break

cv2.destroyAllWindows()
