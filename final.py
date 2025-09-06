import cv2
import time
import numpy as np

# Set up video writer
fourcc = cv2.VideoWriter_fourcc(*'XVID')
out = cv2.VideoWriter('output.avi', fourcc, 20.0, (640, 480))

cap = cv2.VideoCapture(0)

# Allow camera to warm up
time.sleep(3)

# Capture background
for i in range(60):
    ret, background = cap.read()
background = np.flip(background, axis=1)

while cap.isOpened():
    ret, image = cap.read()
    if not ret:
        break

    image = np.flip(image, axis=1)
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 🔥 Narrowed red color ranges (to avoid skin detection)
    lower_red1 = np.array([0, 150, 100])
    upper_red1 = np.array([8, 255, 255])
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)

    lower_red2 = np.array([172, 150, 100])
    upper_red2 = np.array([180, 255, 255])
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = mask1 + mask2

    # 🔥 Smooth the mask
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    mask = cv2.dilate(mask, np.ones((3, 3), np.uint8), iterations=1)
    mask_inv = cv2.bitwise_not(mask)

    # Segment cloak & background
    res1 = cv2.bitwise_and(image, image, mask=mask_inv)
    res2 = cv2.bitwise_and(background, background, mask=mask)

    finalOutput = cv2.addWeighted(res1, 1, res2, 1, 0)

    out.write(finalOutput)
    cv2.imshow("Magic Cloak", finalOutput)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

 




