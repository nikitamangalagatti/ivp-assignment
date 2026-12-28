import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read the input image
img = cv2.imread('image.jpg')

# Convert BGR to RGB
img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Extract RGB channels
R = img.copy()
R[:, :, 1] = 0
R[:, :, 2] = 0

G = img.copy()
G[:, :, 0] = 0
G[:, :, 2] = 0

B = img.copy()
B[:, :, 0] = 0
B[:, :, 1] = 0

# Display in four quadrants
plt.figure(figsize=(10, 8))

plt.subplot(2, 2, 1)
plt.imshow(R)
plt.title('Red Component')
plt.axis('off')

plt.subplot(2, 2, 2)
plt.imshow(G)
plt.title('Green Component')
plt.axis('off')

plt.subplot(2, 2, 3)
plt.imshow(B)
plt.title('Blue Component')
plt.axis('off')

plt.subplot(2, 2, 4)
plt.imshow(img)
plt.title('Original Image')
plt.axis('off')

plt.tight_layout()
plt.show()