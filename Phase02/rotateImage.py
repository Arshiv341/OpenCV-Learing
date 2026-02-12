import cv2
image = cv2.imread("image.png")
if image is None:
    print("image not found")
else:
    h,w=image.shape[:2]
    M = cv2.getRotationMatrix2D((w//2,h//2),+40,1.0)
    rotate_image=cv2.warpAffine(image,M,(w,h))
    cv2.imwrite("rotated.png",rotate_image)
    cv2.imshow("rotated Image",rotate_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()