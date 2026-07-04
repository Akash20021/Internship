import numpy as np
import cv2

# Create blank black image
canvas = np.zeros((500, 500, 3), dtype="uint8")

# Draw a green line
cv2.line(canvas, (0, 0), (500, 500), (0, 255, 0), 3)

# Draw blue rectangle
cv2.rectangle(canvas, (50, 50), (200, 200), (255, 0, 0), 3)

# Draw filled red circle
cv2.circle(canvas, (350, 150), 60, (0, 0, 255), -1)

# Draw white text
cv2.putText(
    canvas,
    "PixelBotix Day 4",
    (80, 300),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 255, 255),
    2
)

# Draw simple house
# House body
cv2.rectangle(canvas, (150, 350), (300, 450), (0, 255, 255), -1)

# Roof
points = np.array([[150, 350], [225, 280], [300, 350]])
cv2.polylines(canvas, [points], True, (255, 255, 255), 3)

# Door
cv2.rectangle(canvas, (210, 390), (250, 450), (100, 50, 0), -1)

# Show image
cv2.imshow("Drawing Shapes", canvas)

# Save image
cv2.imwrite("shapes_output.png", canvas)

print("Image saved as shapes_output.png")

# Wait for key press
cv2.waitKey(0)

# Close windows
cv2.destroyAllWindows()