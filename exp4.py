
import cv2
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread('image.jpg')

# Convert BGR to RGB
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Find image negative
negative = 255 - img

# Display original and negative images
plt.figure(figsize=(10, 4))

plt.subplot(1, 2, 1)
plt.imshow(img)
plt.title('Original Image')
plt.axis('off')

plt.subplot(1, 2, 2)
plt.imshow(negative)
plt.title('Negative Image')
plt.axis('off')

plt.tight_layout()
plt.show()
