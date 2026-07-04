import cv2
import argparse

ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

if image is None:
    print("Cannot load image")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Blur image
blurred = cv2.GaussianBlur(gray, (5, 5), 0)

# Threshold
_, thresh = cv2.threshold(
    blurred,
    60,
    255,
    cv2.THRESH_BINARY
)

# Find contours
contours, _ = cv2.findContours(
    thresh,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

output = image.copy()

count = 0

for c in contours:

    area = cv2.contourArea(c)

    if area > 100:

        count += 1

        x, y, w, h = cv2.boundingRect(c)

        cv2.rectangle(
            output,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            output,
            str(count),
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2
        )

print("Objects Found:", count)

cv2.imwrite("threshold.png", thresh)
cv2.imwrite("counted_objects.png", output)

cv2.imshow("Threshold", thresh)
cv2.imshow("Detected Objects", output)

cv2.waitKey(0)
cv2.destroyAllWindows()