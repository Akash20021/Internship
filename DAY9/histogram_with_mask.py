from matplotlib import pyplot as plt
import numpy as np
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
args = vars(ap.parse_args())

image = cv2.imread(args["image"])
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

mask = np.zeros(gray.shape, dtype="uint8")

cv2.circle(
    mask,
    (gray.shape[1]//2, gray.shape[0]//2),
    100,
    255,
    -1
)

masked = cv2.bitwise_and(gray, gray, mask=mask)

hist = cv2.calcHist([masked], [0], mask, [256], [0,256])

plt.figure()
plt.title("Masked Histogram")
plt.plot(hist)

plt.savefig("masked_histogram.png")
plt.show()

cv2.imwrite("masked_image.png", masked)