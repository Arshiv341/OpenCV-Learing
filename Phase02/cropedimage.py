import cv2;
image = cv2.imread("image.png")
if image is None:
    print("image Not found")
else:
    cropped_ima = image[100:200,50:150]
    cv2.imwrite("cropped.png",cropped_ima)
    cv2.imshow("croppedimage",cropped_ima)
    cv2.waitKey(0)
    cv2.destroyAllWindows()