import cv2
import argparse
import os

# --------------------------
# Arguments
# --------------------------
ap = argparse.ArgumentParser()

ap.add_argument("-i","--image",required=True)

args=vars(ap.parse_args())

image=cv2.imread(args["image"])

if image is None:
    print("Cannot load image")
    exit()

os.makedirs("outputs",exist_ok=True)

# --------------------------
# Gray
# --------------------------

gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

cv2.imwrite("outputs/01_gray.jpg",gray)

# --------------------------
# Histogram Equalization
# --------------------------

equalized=cv2.equalizeHist(gray)

cv2.imwrite("outputs/02_equalized.jpg",equalized)

# --------------------------
# Gaussian Blur
# --------------------------

blur=cv2.GaussianBlur(equalized,(5,5),0)

cv2.imwrite("outputs/03_blurred.jpg",blur)

# --------------------------
# Threshold
# --------------------------

_,thresh=cv2.threshold(
    blur,
    0,
    255,
    cv2.THRESH_BINARY+cv2.THRESH_OTSU
)

cv2.imwrite("outputs/04_threshold.jpg",thresh)

# --------------------------
# Edge Detection
# --------------------------

edges=cv2.Canny(blur,50,150)

cv2.imwrite("outputs/05_edges.jpg",edges)

# --------------------------
# Contours
# --------------------------

contours,_=cv2.findContours(
    thresh,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

output=image.copy()

count=0

for c in contours:

    area=cv2.contourArea(c)

    if area>100:

        count+=1

        x,y,w,h=cv2.boundingRect(c)

        cv2.rectangle(
            output,
            (x,y),
            (x+w,y+h),
            (0,255,0),
            2
        )

        cv2.putText(
            output,
            str(count),
            (x,y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,0,255),
            2
        )

cv2.imwrite("outputs/06_detected.jpg",output)

# --------------------------
# Report
# --------------------------

report=f"""
DAY 14 MINI PROJECT

Processing Steps

1. Loaded Image
2. Converted to Grayscale
3. Histogram Equalization
4. Gaussian Blur
5. Thresholding
6. Edge Detection
7. Contour Detection

Objects Detected : {count}

Project Completed Successfully
"""

with open(
    "outputs/REPORT.txt",
    "w",
    encoding="utf-8"
) as f:

    f.write(report)

print(report)

cv2.imshow("Detected Objects",output)

cv2.waitKey(0)

cv2.destroyAllWindows()