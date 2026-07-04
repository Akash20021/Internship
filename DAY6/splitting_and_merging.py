import cv2
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

# Split channels
(B, G, R) = cv2.split(image)

# Show channels
cv2.imshow("Blue", B)
cv2.imshow("Green", G)
cv2.imshow("Red", R)

# Merge channels
merged = cv2.merge([B, G, R])

cv2.imshow("Merged", merged)

# Save output
cv2.imwrite("merged.png", merged)

cv2.waitKey(0)
cv2.destroyAllWindows()