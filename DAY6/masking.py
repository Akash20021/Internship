import numpy as np
import argparse
import cv2

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

# Create mask
mask = np.zeros(image.shape[:2], dtype="uint8")

# Draw white circle on mask
cv2.circle(mask, (150, 150), 100, 255, -1)

# Apply mask
masked = cv2.bitwise_and(image, image, mask=mask)

# Show results
cv2.imshow("Mask", mask)
cv2.imshow("Masked Image", masked)

# Save output
cv2.imwrite("masked.png", masked)

cv2.waitKey(0)
cv2.destroyAllWindows()