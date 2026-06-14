import cv2
image = cv2.imread("xbox.png")
platform = input("Enter platform (instagram, tiktok, youtube): ").lower()
sizes = {"instagram": (1080, 1080),"tiktok": (1080, 1920),"youtube": (1280, 720)}
if platform in sizes:
    width, height = sizes[platform]
    resized = cv2.resize(image, (width, height))
    filename = f"{platform}_xbox.png"
    cv2.imwrite(filename, resized)
    print(f"Saved as {filename}")
    cv2.imshow("Resized Image", resized)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
else:
    print("Invalid platform selected.")