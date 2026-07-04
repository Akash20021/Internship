import cv2
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

if image is None:
    print("Cannot load image")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Convert to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Convert to LAB
lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

# Save outputs
cv2.imwrite("gray.jpg", gray)
cv2.imwrite("hsv.jpg", hsv)
cv2.imwrite("lab.jpg", lab)

# Show windows
cv2.imshow("Original", image)
cv2.imshow("Gray", gray)
cv2.imshow("HSV", hsv)
cv2.imshow("LAB", lab)

print("Saved:")
print("gray.jpg")
print("hsv.jpg")
print("lab.jpg")

cv2.waitKey(0)
cv2.destroyAllWindows()