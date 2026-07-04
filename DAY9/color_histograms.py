from matplotlib import pyplot as plt
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
args = vars(ap.parse_args())

image = cv2.imread(args["image"])

colors = ("b", "g", "r")

plt.figure()
plt.title("Color Histogram")

for i, col in enumerate(colors):
    hist = cv2.calcHist([image], [i], None, [256], [0,256])
    plt.plot(hist, color=col)

plt.savefig("color_histogram.png")
plt.show()