import cv2
image = cv2.imread("image.png")
if image is None:
    print("image not loaded")
else:
    fliped = cv2.flip(image,-1)
    cv2.imwrite("fliped.png",fliped)
    cv2.imshow("flipedimage",fliped)
    cv2.waitKey(0)
    cv2.destroyAllWindows()