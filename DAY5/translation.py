import cv2
import argparse
import imutils

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
args = vars(ap.parse_args())

image = cv2.imread(args["image"])

shifted = imutils.translate(image, 100, 50)

cv2.imshow("Translated", shifted)

cv2.imwrite("translated.png", shifted)

cv2.waitKey(0)
cv2.destroyAllWindows()