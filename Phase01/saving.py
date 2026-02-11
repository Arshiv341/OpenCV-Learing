import cv2
image = cv2.imread("image.png")
if image is not None:
    success = cv2.imwrite("output.png",image)
    if success:
        print("image saved")
    else:
        print("image not saved")
else:
    print("Error: Image could not found")