import cv2
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

_, thresh = cv2.threshold(
    gray,
    127,
    255,
    cv2.THRESH_BINARY
)

_, thresh_inv = cv2.threshold(
    gray,
    127,
    255,
    cv2.THRESH_BINARY_INV
)

cv2.imwrite("binary.png", thresh)
cv2.imwrite("binary_inverse.png", thresh_inv)

cv2.imshow("Binary", thresh)
cv2.imshow("Binary Inverse", thresh_inv)

cv2.waitKey(0)
cv2.destroyAllWindows()