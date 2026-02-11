import cv2
image = cv2.imread("image.png")
if image is None:
    print("Erroe: Image not found")
else:
    cv2.imshow("Image Showing",image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()