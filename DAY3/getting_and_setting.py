import cv2
import argparse

# Create argument parser
ap = argparse.ArgumentParser()

# Add image argument
ap.add_argument("-i", "--image", required=True,
    help="Path to the image")

# Parse arguments
args = vars(ap.parse_args())

# Load image
image = cv2.imread(args["image"])

# Check image
if image is None:
    print("Error loading image!")
    exit()

# Show original image
cv2.imshow("Original Image", image)

# Get pixel value at x=50, y=50
(b, g, r) = image[50, 50]

print("Pixel at (50,50)")
print("Red:", r)
print("Green:", g)
print("Blue:", b)

# Change pixel color to red
image[50, 50] = (0, 0, 255)

# Create a small blue square
image[100:200, 100:200] = (255, 0, 0)

# Crop part of image
cropped = image[50:250, 50:250]

# Show modified image
cv2.imshow("Modified Image", image)

# Show cropped image
cv2.imshow("Cropped Image", cropped)

# Save output images
cv2.imwrite("modified_output.jpg", image)
cv2.imwrite("cropped_output.jpg", cropped)

print("Images saved successfully!")

# Wait for key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()