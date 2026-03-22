import numpy as np
import matplotlib.pyplot as plt
from PIL import Image
import os
import math

def calculate_psnr(original, denoised):
    mse = np.mean((original - denoised) ** 2)
    if mse == 0:
        return 100
    return 10 * math.log10((255 ** 2) / mse)

def manual_skew_kurtosis(img):
    flat = img.flatten()
    N = len(flat)

    mean = np.sum(flat) / N
    variance = np.sum((flat - mean) ** 2) / N
    std = np.sqrt(variance)

    if std == 0:
        return 0, 0

    skewness = np.sum(((flat - mean) / std) ** 3) / N
    kurt = np.sum(((flat - mean) / std) ** 4) / N - 3

    return skewness, kurt


def classify_noise(img):

    flat = img.flatten()

    salt = np.sum(flat == 255) / len(flat)
    pepper = np.sum(flat == 0) / len(flat)

    s, k = manual_skew_kurtosis(img)

    print("Skewness:", s)
    print("Kurtosis:", k)

    if salt > 0.02 or pepper > 0.02:
        return "Salt & Pepper"

    if abs(s) < 0.3 and abs(k) < 1:
        return "Gaussian"

    if s > 2:
        return "Exponential"

    if 0.5 < s <= 2 and k < 3:
        return "Rayleigh"

    if 0.5 < s <= 2 and k >= 3:
        return "Erlang"

    return "Uniform"

def mean_filter(img, k=3):
    pad = k // 2
    padded = np.pad(img, pad, mode='reflect')
    out = np.zeros_like(img)

    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            region = padded[i:i+k, j:j+k]
            out[i,j] = np.mean(region)
    return out

def median_filter(img, k=3):
    pad = k // 2
    padded = np.pad(img, pad, mode='reflect')
    out = np.zeros_like(img)

    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            region = padded[i:i+k, j:j+k]
            out[i,j] = np.median(region)
    return out

def gaussian_lpf(img, D0=30):

    M,N = img.shape
    u = np.arange(M)
    v = np.arange(N)
    U,V = np.meshgrid(u,v,indexing='ij')

    D = np.sqrt((U-M/2)**2 + (V-N/2)**2)
    H = np.exp(-(D**2)/(2*(D0**2)))

    F = np.fft.fftshift(np.fft.fft2(img))
    G = H * F
    g = np.abs(np.fft.ifft2(np.fft.ifftshift(G)))

    return g


folder = r"C:\Users\Harshil\Downloads\Lab_5"


original_img = Image.open(os.path.join(folder, "0.tif")).convert('L')

plt.figure(figsize=(5,5))
plt.imshow(original_img, cmap='gray')
plt.title("Original Image (0.tif)")
plt.axis("off")
plt.show()

for i in range(1,8):

    print("Processing Image", i)
    

    img = Image.open(os.path.join(folder, f"{i}.tif")).convert('L')
    img_np = np.array(img, dtype=np.float32)

    # Histogram
    plt.hist(img_np.flatten(), bins=256, range=(0,255))
    plt.title(f"Histogram - Image {i}")
    plt.show()

    # Noise Type
    noise = classify_noise(img_np)
    print("Predicted Noise Type:", noise)

    # Spatial Filter
    if noise == "Salt & Pepper":
        spatial = median_filter(img_np, 3)
        filter_used = "Median Filter"
    else:
        spatial = mean_filter(img_np, 3)
        filter_used = "Mean Filter"

    # Frequency Filter
    freq = gaussian_lpf(img_np, 30)

    spatial = np.clip(spatial,0,255)
    freq = np.clip(freq,0,255)

    if i <= 6:

        original_np = np.array(original_img, dtype=np.float32)

        psnr_spatial = calculate_psnr(original_np, spatial)
        psnr_freq = calculate_psnr(original_np, freq)

        print("Spatial Filter Used:", filter_used)
        print("PSNR Spatial:", psnr_spatial)
        print("PSNR Frequency:", psnr_freq)

        plt.figure(figsize=(16,4))

        plt.subplot(1,4,1)
        plt.imshow(original_np, cmap='gray')
        plt.title("Original")

        plt.subplot(1,4,2)
        plt.imshow(img_np, cmap='gray')
        plt.title("Noisy")

        plt.subplot(1,4,3)
        plt.imshow(spatial, cmap='gray')
        plt.title(f"{filter_used}\nPSNR={psnr_spatial:.2f}")

        plt.subplot(1,4,4)
        plt.imshow(freq, cmap='gray')
        plt.title(f"Gaussian LPF\nPSNR={psnr_freq:.2f}")

    else:

        print("Original image not available for Image 7.")
        print("PSNR calculation skipped.")

        plt.figure(figsize=(12,4))

        plt.subplot(1,3,1)
        plt.imshow(img_np, cmap='gray')
        plt.title("Noisy")

        plt.subplot(1,3,2)
        plt.imshow(spatial, cmap='gray')
        plt.title(filter_used)

        plt.subplot(1,3,3)
        plt.imshow(freq, cmap='gray')
        plt.title("Gaussian LPF")

    plt.tight_layout()
    plt.show()

