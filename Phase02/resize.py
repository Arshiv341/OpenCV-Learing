import cv2
image = cv2.imread("image.png")
if image is None:
    print("Image not found")
else:
    print("image loaded")
    #width,height
    resize=cv2.resize(image,(150,150))
    cv2.imshow("resize image",resize)
    cv2.waitKey(0)
    cv2.imwrite("resizeImage.png",resize)
    cv2.destroyAllWindows()