import numpy as np
import cv2

# Create blank image
rectangle = np.zeros((300, 300), dtype="uint8")
circle = np.zeros((300, 300), dtype="uint8")

# Draw rectangle
cv2.rectangle(rectangle, (50, 50), (250, 250), 255, -1)

# Draw circle
cv2.circle(circle, (150, 150), 100, 255, -1)

# Bitwise operations
bitwiseAnd = cv2.bitwise_and(rectangle, circle)
bitwiseOr = cv2.bitwise_or(rectangle, circle)
bitwiseXor = cv2.bitwise_xor(rectangle, circle)

# Show images
cv2.imshow("Rectangle", rectangle)
cv2.imshow("Circle", circle)
cv2.imshow("AND", bitwiseAnd)
cv2.imshow("OR", bitwiseOr)
cv2.imshow("XOR", bitwiseXor)

# Save outputs
cv2.imwrite("bitwise_and.png", bitwiseAnd)
cv2.imwrite("bitwise_or.png", bitwiseOr)
cv2.imwrite("bitwise_xor.png", bitwiseXor)

cv2.waitKey(0)
cv2.destroyAllWindows()