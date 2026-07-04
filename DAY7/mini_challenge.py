import cv2
import numpy as np
import argparse
import os
import imutils

# -------------------------
# Arguments
# -------------------------
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True)
ap.add_argument("-b", "--blend", required=False)

args = vars(ap.parse_args())

image = cv2.imread(args["image"])

if image is None:
    print("Cannot load image")
    exit()

if args["blend"]:
    blend = cv2.imread(args["blend"])
else:
    blend = image.copy()

blend = cv2.resize(blend, (image.shape[1], image.shape[0]))

os.makedirs("outputs", exist_ok=True)

# -------------------------
# 1. Annotate Image
# -------------------------
annotated = image.copy()

cv2.rectangle(annotated, (30,30), (220,220), (0,255,0),3)
cv2.circle(annotated, (350,150),60,(255,0,0),3)
cv2.line(annotated,(0,0),
         (image.shape[1],image.shape[0]),
         (0,255,255),2)

cv2.putText(
    annotated,
    "DAY 7 PROJECT",
    (20,image.shape[0]-20),
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255,255,255),
    2
)

cv2.imwrite("outputs/01_annotated.png",annotated)

# -------------------------
# 2. Resize
# -------------------------
resized = imutils.resize(image,width=400)

cv2.imwrite("outputs/02_resized.png",resized)

# -------------------------
# 3. Rotate
# -------------------------
rotated = imutils.rotate(image,45)

cv2.imwrite("outputs/03_rotated.png",rotated)

# -------------------------
# 4. Flip
# -------------------------
flipped = imutils.flip(image,"horizontal")

cv2.imwrite("outputs/04_flipped.png",flipped)

# -------------------------
# 5. Crop
# -------------------------
cropped = imutils.crop(
    image,
    50,
    image.shape[0]-50,
    50,
    image.shape[1]-50
)

cv2.imwrite("outputs/05_cropped.png",cropped)

# -------------------------
# 6. Blend
# -------------------------
blended = cv2.addWeighted(
    image,
    0.6,
    blend,
    0.4,
    0
)

cv2.imwrite("outputs/06_blended.png",blended)

# -------------------------
# 7. Mask
# -------------------------
mask = np.zeros(image.shape[:2],dtype="uint8")

center=(image.shape[1]//2,image.shape[0]//2)

radius=min(image.shape[0],image.shape[1])//3

cv2.circle(mask,center,radius,255,-1)

masked=cv2.bitwise_and(image,image,mask=mask)

cv2.imwrite("outputs/07_mask.png",mask)
cv2.imwrite("outputs/08_masked.png",masked)

# -------------------------
# 8. Inverted Mask
# -------------------------
inv=cv2.bitwise_not(mask)

masked_inv=cv2.bitwise_and(image,image,mask=inv)

cv2.imwrite("outputs/09_masked_inverted.png",masked_inv)

# -------------------------
# 9. Gradient Mask
# -------------------------
gradient=np.tile(
    np.linspace(
        0,
        255,
        image.shape[1],
        dtype=np.uint8
    ),
    (image.shape[0],1)
)

gradient_mask=cv2.bitwise_and(image,image,mask=gradient)

cv2.imwrite(
    "outputs/10_gradient_masked.png",
    gradient_mask
)

# -------------------------
# 10. Master Collage
# -------------------------
imgs=[
    cv2.resize(annotated,(250,180)),
    cv2.resize(resized,(250,180)),
    cv2.resize(rotated,(250,180)),
    cv2.resize(flipped,(250,180)),
    cv2.resize(cropped,(250,180)),
    cv2.resize(masked,(250,180))
]

top=np.hstack(imgs[:3])
bottom=np.hstack(imgs[3:])

collage=np.vstack([top,bottom])

cv2.imwrite(
    "outputs/11_master_collage.png",
    collage
)

# -------------------------
# Report
# -------------------------
report="""
DAY 7 MINI PROJECT

Completed:
✔ Annotation
✔ Resize
✔ Rotate
✔ Flip
✔ Crop
✔ Blend
✔ Mask
✔ Inverted Mask
✔ Gradient Mask
✔ Master Collage

Status : SUCCESS
"""

with open("outputs/REPORT.txt", "w", encoding="utf-8") as f:
    f.write(report)

print(report)

cv2.imwrite("outputs/11_master_collage.png", collage)
print("Mini project completed successfully!")