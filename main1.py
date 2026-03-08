import cv2
import matplotlib.pyplot as plt #creating grid system

img= cv2.imread("images.jpg")
# converting bgr to rgb
img_rgb= cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
plt.imshow(img_rgb)
plt.show()

grey_img= cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
plt.imshow(grey_img, cmap="gray")
plt.show()

cropped_img= img[100:300, 200:400]
cropped_rgb= cv2.cvtColor( cropped_img, cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.show()


