import cv2
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

if image is None:
    print("Cannot load image")
    exit()

# Average Blur
average = cv2.blur(image, (11, 11))

# Gaussian Blur
gaussian = cv2.GaussianBlur(image, (11, 11), 0)

# Median Blur
median = cv2.medianBlur(image, 11)

# Bilateral Filter
bilateral = cv2.bilateralFilter(image, 9, 75, 75)

# Save outputs
cv2.imwrite("average_blur.jpg", average)
cv2.imwrite("gaussian_blur.jpg", gaussian)
cv2.imwrite("median_blur.jpg", median)
cv2.imwrite("bilateral_blur.jpg", bilateral)

# Show images
cv2.imshow("Original", image)
cv2.imshow("Average", average)
cv2.imshow("Gaussian", gaussian)
cv2.imshow("Median", median)
cv2.imshow("Bilateral", bilateral)

print("All blur images saved.")

cv2.waitKey(0)
cv2.destroyAllWindows()