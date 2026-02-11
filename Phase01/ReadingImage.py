import cv2
image = cv2.imread("image.png",-1)
if image is None:
    print("Erroe: Image not found")
else:
    print("Image loaded successfully")