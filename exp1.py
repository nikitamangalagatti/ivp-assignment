import cv2
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread('image.jpg')

# Convert BGR image into RGB
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Convert image into grayscale
gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)

# Convert grayscale image into binary
ret, binary = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY)

# Display all three images
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
plt.imshow(img)
plt.title('Original Image')
plt.axis('off')

plt.subplot(1, 3, 2)
plt.imshow(gray, cmap='gray')
plt.title('Grayscale Image')
plt.axis('off')

plt.subplot(1, 3, 3)
plt.imshow(binary, cmap='gray')
plt.title('Binary Image')
plt.axis('off')

plt.show()