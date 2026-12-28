
import numpy as np
import matplotlib.pyplot as plt

# 1D Cosine Signal
w = np.pi / 4
n = np.arange(0, 100)
x = np.cos(w * n)

plt.figure(figsize=(8, 3))
plt.plot(n, x)
plt.title("1D Cosine Signal")
plt.xlabel("n")
plt.ylabel("Amplitude")
plt.grid()
plt.show()

# 2D Cosine Signal
w1 = np.arange(0, np.pi + 0.001, np.pi/8)
w2 = np.arange(0, np.pi + 0.001, np.pi/8)

X, Y = np.meshgrid(np.arange(0, 50), np.arange(0, 50))

plt.figure(figsize=(12, 10))

for i, a in enumerate(w1):
    for j, b in enumerate(w2):
        Z = np.cos(a * X + b * Y)

        plt.subplot(9, 9, i * 9 + j + 1)
        plt.imshow(Z, cmap='gray')
        plt.title(f'{a/np.pi:.2f}π, {b/np.pi:.2f}π',
                  fontsize=6)
        plt.axis('off')

plt.suptitle("2D Cosine Signals for Different Frequencies")
plt.tight_layout()
plt.show()
