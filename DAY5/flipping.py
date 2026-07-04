import cv2
import argparse
import imutils

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
args = vars(ap.parse_args())

image = cv2.imread(args["image"])

flipped = imutils.flip(image, "horizontal")

cv2.imshow("Flipped", flipped)

cv2.imwrite("flipped.png", flipped)

cv2.waitKey(0)
cv2.destroyAllWindows()