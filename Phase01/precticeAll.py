import cv2
ritik = cv2.imread("image.png")
if ritik is None:
    print("Error: image not found")
else:
    cv2.imshow("Ritik Tiwari",ritik)
    cv2.imwrite("newPrecticeImage.png",ritik)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    image=cv2.imread("newPrecticeImage.png")
    h, w, c =ritik.shape
    print(f"Image Loaded:\nHeigth:{h}\nWidth:{w}")
    print("old image graycode: ")
    Graycod = cv2.cvtColor(ritik,cv2.COLOR_BGR2GRAY)
    print(Graycod)
    print("new image graycode")
    gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    print(gray)
    print("code is execute succusefully")
print("project is terminate")