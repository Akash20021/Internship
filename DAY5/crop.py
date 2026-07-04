import cv2
import argparse
import imutils

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
args = vars(ap.parse_args())

image = cv2.imread(args["image"])

cropped = imutils.crop(image, 50, 300, 50, 300)

cv2.imshow("Cropped", cropped)

cv2.imwrite("cropped.png", cropped)

cv2.waitKey(0)
cv2.destroyAllWindows()