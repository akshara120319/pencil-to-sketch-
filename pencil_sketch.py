import cv2

# Load image
image = cv2.imread(r"C:\Users\akshat\OneDrive\Desktop\Project\pencil2sketch\ganpati.png")
   # replace with your image file
if image is None:
    raise FileNotFoundError("Image not found. Place 'ganpati.png' in the same folder as this script.")

# -------- Resize image to fit screen --------
max_width = 800
max_height = 600
h, w = image.shape[:2]

scale = min(max_width / w, max_height / h)  # find scale factor
new_w = int(w * scale)
new_h = int(h * scale)

image = cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)

# Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Invert grayscale
inverted_image = 255 - gray_image

# Blur the inverted image
blurred = cv2.GaussianBlur(inverted_image, (21, 21), 0)

# Invert the blurred image
inverted_blurred = 255 - blurred

# Create pencil sketch
pencil_sketch = cv2.divide(gray_image, inverted_blurred, scale=256.0)

# Show results
cv2.imshow("Original", image)
cv2.imshow("Pencil Sketch", pencil_sketch)

# Wait for key press and close
cv2.waitKey(0)
cv2.destroyAllWindows()

# Save output
cv2.imwrite("ganpati_sketch.jpg", pencil_sketch)
print("✅ Pencil sketch saved as ganpati_sketch.jpg")
