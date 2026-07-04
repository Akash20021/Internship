import cv2
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

blurred = cv2.GaussianBlur(
    gray,
    (5,5),
    0
)

edges = cv2.Canny(
    blurred,
    50,
    150
)

cv2.imwrite("canny_edges.png", edges)

cv2.imshow("Edges", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()