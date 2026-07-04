import cv2
import argparse
import imutils

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
args = vars(ap.parse_args())

image = cv2.imread(args["image"])

resized = imutils.resize(image, width=300)

cv2.imshow("Resized", resized)

cv2.imwrite("resized.png", resized)

cv2.waitKey(0)
cv2.destroyAllWindows()