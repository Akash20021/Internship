import cv2
import argparse
import imutils

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
args = vars(ap.parse_args())

image = cv2.imread(args["image"])

rotated = imutils.rotate(image, 45)

cv2.imshow("Rotated", rotated)

cv2.imwrite("rotated.png", rotated)

cv2.waitKey(0)
cv2.destroyAllWindows()