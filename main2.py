import cv2
import matplotlib.pyplot as plt
import numpy as np

img= cv2.imread("images.jpg")
img_rgb= cv2.cvtColor( img, cv2.COLOR_BGR2RGB)
(h,w)= img.shape[:2]
centre= (h//2, w//2)
m= cv2.getRotationMatrix2D(centre, 45, 1)
rotated= cv2.warpAffine( img, m, (w,h))
rotated_rgb = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.show()

brightness_matrix= np.ones(img.shape, dtype="uint8")*50
brighter= cv2.add(img, brightness_matrix )
brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.show()
