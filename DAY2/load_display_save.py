import cv2
import argparse

# Create argument parser
ap = argparse.ArgumentParser()

# Add image argument
ap.add_argument("-i", "--image", required=True,
    help="Path to the image")

# Get arguments
args = vars(ap.parse_args())

# Load the image
image = cv2.imread(args["image"])

# Check if image loaded properly
if image is None:
    print("Error loading image!")
    exit()

# Show image information
print("Image loaded successfully!")
print("Width:", image.shape[1], "pixels")
print("Height:", image.shape[0], "pixels")
print("Channels:", image.shape[2])

# Display image
cv2.imshow("Dinosaur Image", image)

# Save output image
cv2.imwrite("output.jpg", image)

print("Image saved as output.jpg")

# Wait until key press
cv2.waitKey(0)

# Close all windows
cv2.destroyAllWindows()