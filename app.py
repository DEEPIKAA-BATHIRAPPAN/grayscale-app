from PIL import Image
import os

# Read image
img = Image.open("sample.jpg")

# Display original image details
print("Original Image")
print("Size :", img.size)
print("Mode :", img.mode)
print("Format :", img.format)

# Convert to grayscale
gray = img.convert("L")

# Create output folder
os.makedirs("output", exist_ok=True)

# Save grayscale image
gray.save("output/grayscale.jpg")

# Display grayscale image details
print("\nGrayscale Image")
print("Size :", gray.size)
print("Mode :", gray.mode)
print("Format :", img.format)

print("\nImage converted successfully!")
print("Saved as: output/grayscale.jpg")