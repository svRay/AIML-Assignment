import cv2

img = cv2.imread("bersek.png")

if img is None:
    print("Error loading image")
else:
    print("Shape:", img.shape)
    print("Pixel at (0,0):", img[0,0])

    b, g, r = cv2.split(img)

    print("Blue:", b.shape)
    print("Green:", g.shape)
    print("Red:", r.shape)