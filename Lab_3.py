import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

def image_negative():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0304(a)(breast_digital_Xray).tif").convert("L")
    img_array = np.array(img)
    L = 256
    neg_array = (L - 1) - img_array
    neg_img = Image.fromarray(neg_array.astype(np.uint8))
    img.show(title="Original Image")
    neg_img.show(title="Negative Image")

def log_transformation():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0305(a)(DFT_no_log).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)
    
    c = 255 / np.log(1 + 255)
    log_array = c * np.log(1 + img_array)
    log_img = Image.fromarray(log_array.astype(np.uint8))
    img.show(title="Original Image")
    log_img.show(title="Log Transformed Image")

def gamma_correction_ramp():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0307(a)(intensity_ramp).tif").convert("L")
    ramp = np.array(img, dtype=np.float32) / 255.0
    gamma_monitor = 2.5
    monitor_output = ramp ** gamma_monitor
    monitor_img = Image.fromarray((monitor_output * 255).astype(np.uint8))
    gamma_corrected = ramp ** (1 / gamma_monitor)
    gamma_corrected_img = Image.fromarray((gamma_corrected * 255).astype(np.uint8))
    corrected_monitor = gamma_corrected ** gamma_monitor
    corrected_monitor_img = Image.fromarray((corrected_monitor * 255).astype(np.uint8))

    
    img.show(title="(a) Intensity Ramp Image")
    monitor_img.show(title="(b) Ramp on Gamma = 2.5 Monitor")
    gamma_corrected_img.show(title="(c) Gamma Corrected Image")
    corrected_monitor_img.show(title="(d) Corrected Image on Same Monitor")


def gamma_correction_mri():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0308(a)(fractured_spine).tif").convert("L")
    img_array = np.array(img, dtype=np.float32) / 255.0
    gamma = 0.4
    c = 1.0
    output = c * (img_array ** gamma)
    output = output * 255
    out_img = Image.fromarray(output.astype(np.uint8))
    img.show(title="Original MRI Image")
    out_img.show(title="Gamma Corrected MRI Image")

def gamma_correction_aerial():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0309(a)(washed_out_aerial_image).tif").convert("L")
    img_array = np.array(img, dtype=np.float32) / 255.0
    gamma = 4.0
    c = 1.0
    output = c * (img_array ** gamma)
    output = output * 255
    out_img = Image.fromarray(output.astype(np.uint8))

    img.show(title="Original Aerial Image")
    out_img.show(title="Gamma Corrected Aerial Image")

def contrast_stretching_and_thresholding():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0310(b)(washed_out_pollen_image).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)
    r1, r2 = 70, 140
    s1, s2 = 0, 255
    stretched = np.zeros_like(img_array)
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            r = img_array[i, j]

            if r <= r1:
                stretched[i, j] = s1
            elif r >= r2:
                stretched[i, j] = s2
            else:
                stretched[i, j] = ((s2 - s1) / (r2 - r1)) * (r - r1) + s1

    stretched_img = Image.fromarray(stretched.astype(np.uint8))
    T = 120
    thresholded = np.zeros_like(img_array)
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            if img_array[i, j] >= T:
                thresholded[i, j] = 255
            else:
                thresholded[i, j] = 0
    thresholded_img = Image.fromarray(thresholded.astype(np.uint8))
    img.show(title="(b) Low Contrast Image")
    stretched_img.show(title="(c) Contrast Stretched Image")
    thresholded_img.show(title="(d) Thresholded Image")

def intensity_level_slicing():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0312(a)(kidney).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)
    r1, r2 = 150, 220   

    sliced_binary = np.zeros_like(img_array)
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            if r1 <= img_array[i, j] <= r2:
                sliced_binary[i, j] = 255
            else:
                sliced_binary[i, j] = 0
    sliced_binary_img = Image.fromarray(sliced_binary.astype(np.uint8))

    sliced_preserved = img_array.copy()
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            if r1 <= img_array[i, j] <= r2:
                sliced_preserved[i, j] = 255
    sliced_preserved_img = Image.fromarray(sliced_preserved.astype(np.uint8))

    img.show(title="(a) Original Aortic Angiogram")
    sliced_binary_img.show(title="(b) Intensity Slicing (Background Suppressed)")
    sliced_preserved_img.show(title="(c) Intensity Slicing (Background Preserved)")

def bit_plane_slicing():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0314(a)(100-dollars).tif").convert("L")
    img_array = np.array(img, dtype=np.uint8)
    rows, cols = img_array.shape
    lsb = np.zeros((rows, cols), dtype=np.uint8)
    for i in range(rows):
        for j in range(cols):
            lsb[i, j] = (img_array[i, j] >> 0) & 1
    lsb_img = Image.fromarray(lsb * 255)

    msb = np.zeros((rows, cols), dtype=np.uint8)
    for i in range(rows):
        for j in range(cols):
            msb[i, j] = (img_array[i, j] >> 7) & 1
    msb_img = Image.fromarray(msb * 255)
    img.show(title="(a) Original 8-bit Image")
    lsb_img.show(title="Bit Plane 1 (LSB)")
    msb_img.show(title="Bit Plane 8 (MSB)")

def histogram_processing():
    img_dark = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0316(4)(bottom_left).tif").convert("L")
    img_light = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0316(1)(top_left).tif").convert("L")
    img_low = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0316(2)(2nd_from_top).tif").convert("L")
    img_high = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0316(3)(third_from_top).tif").convert("L")

    images = [img_dark, img_light, img_low, img_high]
    titles = [
        "(a) Dark Image Histogram",
        "(b) Light Image Histogram",
        "(c) Low Contrast Image Histogram",
        "(d) High Contrast Image Histogram"
    ]
    plt.figure(figsize=(12, 8))
    for i in range(4):
        img_array = np.array(images[i])
        hist, gray_levels = np.histogram(
            img_array.flatten(),
            bins=256,
            range=(0, 256)
        )
        hist = hist / hist.sum()
        plt.subplot(2, 2, i + 1)
        plt.plot(gray_levels[:-1], hist)
        plt.xlabel("Gray level r_k")
        plt.ylabel("p_r(r_k)")
        plt.title(titles[i])
        plt.grid(True)

    plt.tight_layout()
    plt.show()

def histogram_curves_only():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0323(a)(mars_moon_phobos).tif").convert("L")
    img_array = np.array(img)
    hist, _ = np.histogram(img_array.flatten(), bins=256, range=(0, 256))
    pdf = hist / hist.sum()

    cdf = np.cumsum(pdf)
    T_r = 255 * cdf   # Equalization transformation

    x = np.arange(256)
    specified_pdf = np.exp(-((x - 128) ** 2) / (2 * 30 ** 2))
    specified_pdf = specified_pdf / specified_pdf.sum()
    specified_cdf = np.cumsum(specified_pdf)

    # Inverse transformation G^{-1}(s_k)
    G_inv = np.zeros(256)
    for k in range(256):
        G_inv[k] = np.argmin(np.abs(specified_cdf - cdf[k]))

    plt.figure(figsize=(10, 6))
    plt.plot(pdf, label="Original Histogram p_r(r_k)")
    plt.plot(T_r / 255, label="Equalization Transform T(r_k)")
    plt.plot(G_inv / 255, label="Specification Transform G⁻¹(s_k)")
    plt.xlabel("Gray level")
    plt.ylabel("Normalized value")
    plt.title("Histogram Processing Curves (Gonzalez)")
    plt.legend()
    plt.grid(True)
    plt.show()

def global_vs_local_histogram_equalization():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0326(a)(embedded_square_noisy_512).tif").convert("L")
    img_array = np.array(img)

    hist, _ = np.histogram(img_array.flatten(), bins=256, range=(0, 256))
    pdf = hist / hist.sum()
    cdf = np.cumsum(pdf)
    global_eq = np.zeros_like(img_array)
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            global_eq[i, j] = int(255 * cdf[img_array[i, j]])
    global_eq_img = Image.fromarray(global_eq.astype(np.uint8))

    window_size = 15   # neighborhood size
    pad = window_size // 2
    padded = np.pad(img_array, pad, mode="reflect")
    local_eq = np.zeros_like(img_array)
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            local_window = padded[i:i+window_size, j:j+window_size]

            local_hist, _ = np.histogram(
                local_window.flatten(),
                bins=256,
                range=(0, 256)
            )
            local_pdf = local_hist / local_hist.sum()
            local_cdf = np.cumsum(local_pdf)
            local_eq[i, j] = int(255 * local_cdf[img_array[i, j]])
    local_eq_img = Image.fromarray(local_eq.astype(np.uint8))

    img.show(title="(a) Original Image")
    global_eq_img.show(title="(b) Global Histogram Equalization")
    local_eq_img.show(title="(c) Local Histogram Equalization")

def lowpass_box_filtering():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0333(a)(test_pattern_blurring_orig).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)

    def box_filter(image, kernel_size):
        pad = kernel_size // 2
        padded = np.pad(image, pad, mode="reflect")
        output = np.zeros_like(image)
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                window = padded[i:i+kernel_size, j:j+kernel_size]
                output[i, j] = np.mean(window)
        return output

    filtered_11 = box_filter(img_array, 11)
    filtered_21 = box_filter(img_array, 21)

    img_11 = Image.fromarray(filtered_11.astype(np.uint8))
    img_21 = Image.fromarray(filtered_21.astype(np.uint8))
    img.show(title="(a) Original Image")
    img_11.show(title="(b) Lowpass Filtered (11x11)")
    img_21.show(title="(c) Lowpass Filtered (21x21)")

def gaussian_lowpass_filtering():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0333(a)(test_pattern_blurring_orig).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)

    def gaussian_kernel(size, sigma):
        k = size // 2
        kernel = np.zeros((size, size), dtype=np.float32)
        for i in range(-k, k + 1):
            for j in range(-k, k + 1):
                kernel[i + k, j + k] = np.exp(-(i**2 + j**2) / (2 * sigma**2))

        kernel = kernel / np.sum(kernel)
        return kernel

    def apply_filter(image, kernel):
        k = kernel.shape[0] // 2
        padded = np.pad(image, k, mode="reflect")
        output = np.zeros_like(image)
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
                output[i, j] = np.sum(region * kernel)
        return output

    kernel_21 = gaussian_kernel(21, 3.5)
    kernel_43 = gaussian_kernel(43, 7)

    filtered_21 = apply_filter(img_array, kernel_21)
    filtered_43 = apply_filter(img_array, kernel_43)

    img_21 = Image.fromarray(filtered_21.astype(np.uint8))
    img_43 = Image.fromarray(filtered_43.astype(np.uint8))
    img.show(title="(a) Original Image")
    img_21.show(title="(b) Gaussian LPF (21x21, σ=3.5)")
    img_43.show(title="(c) Gaussian LPF (43x43, σ=7)")

def gaussian_lpf_and_thresholding():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0334(a)(hubble-original).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)

    def gaussian_kernel(size, sigma):
        k = size // 2
        kernel = np.zeros((size, size), dtype=np.float32)

        for i in range(-k, k + 1):
            for j in range(-k, k + 1):
                kernel[i + k, j + k] = np.exp(-(i**2 + j**2) / (2 * sigma**2))

        kernel = kernel / np.sum(kernel)  # Normalize (K = 1)
        return kernel

    def apply_filter(image, kernel):
        k = kernel.shape[0] // 2
        padded = np.pad(image, k, mode="reflect")
        output = np.zeros_like(image)

        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
                output[i, j] = np.sum(region * kernel)

        return output

    kernel = gaussian_kernel(size=21, sigma=3.5)
    filtered = apply_filter(img_array, kernel)

    filtered_norm = filtered / np.max(filtered)
    T = 0.5  # threshold (can be adjusted)

    thresholded = np.zeros_like(filtered_norm)
    thresholded[filtered_norm >= T] = 1.0

    filtered_img = Image.fromarray(filtered.astype(np.uint8))
    thresholded_img = Image.fromarray((thresholded * 255).astype(np.uint8))
    img.show(title="(a) Original Hubble Image")
    filtered_img.show(title="(b) Gaussian Lowpass Filtered Image")
    thresholded_img.show(title="(c) Thresholded Filtered Image")

def gaussian_vs_median_filtering():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0335(a)(ckt_board_saltpep_prob_pt05).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)

    def gaussian_kernel(size, sigma):
        k = size // 2
        kernel = np.zeros((size, size), dtype=np.float32)
        for i in range(-k, k + 1):
            for j in range(-k, k + 1):
                kernel[i + k, j + k] = np.exp(-(i**2 + j**2) / (2 * sigma**2))
        kernel = kernel / np.sum(kernel)
        return kernel

    def apply_convolution(image, kernel):
        k = kernel.shape[0] // 2
        padded = np.pad(image, k, mode="reflect")
        output = np.zeros_like(image)
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
                output[i, j] = np.sum(region * kernel)
        return output

    gaussian = gaussian_kernel(19, 3)
    gaussian_filtered = apply_convolution(img_array, gaussian)
    gaussian_img = Image.fromarray(gaussian_filtered.astype(np.uint8))

    size = 7
    pad = size // 2
    padded = np.pad(img_array, pad, mode="reflect")
    median_filtered = np.zeros_like(img_array)
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            window = padded[i:i+size, j:j+size]
            median_filtered[i, j] = np.median(window)
    median_img = Image.fromarray(median_filtered.astype(np.uint8))

    img.show(title="(a) Noisy X-ray Image (Salt-and-Pepper)")
    gaussian_img.show(title="(b) Gaussian LPF (19x19, σ=3)")
    median_img.show(title="(c) Median Filter (7x7)")

def laplacian_sharpening_with_scaled_laplacian():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0338(a)(blurry_moon).tif").convert("L")
    img_array = np.array(img, dtype=np.float32)

    laplacian_kernel = np.array([
        [0,  1, 0],
        [1, -4, 1],
        [0,  1, 0]
    ], dtype=np.float32)

    def convolve(image, kernel):
        k = kernel.shape[0] // 2
        padded = np.pad(image, k, mode="reflect")
        output = np.zeros_like(image)
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
                output[i, j] = np.sum(region * kernel)
        return output

    laplacian = convolve(img_array, laplacian_kernel)

    lap_min = laplacian.min()
    lap_max = laplacian.max()
    laplacian_scaled = (laplacian - lap_min) / (lap_max - lap_min)
    laplacian_scaled = laplacian_scaled * 255
    laplacian_scaled_img = Image.fromarray(laplacian_scaled.astype(np.uint8))

    sharpened = img_array - laplacian
    sharpened = np.clip(sharpened, 0, 255)
    sharpened_img = Image.fromarray(sharpened.astype(np.uint8))

    img.show(title="(a) Blurred Image")
    laplacian_scaled_img.show(title="(b) Laplacian Image Scaled to [0,255]")
    sharpened_img.show(title="(c) Sharpened Image (c = -1)")

def highboost_filtering():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0340(a)(dipxe_text).tif").convert("L")
    f = np.array(img, dtype=np.float32)

    def gaussian_kernel(size, sigma):
        k = size // 2
        kernel = np.zeros((size, size), dtype=np.float32)
        for i in range(-k, k + 1):
            for j in range(-k, k + 1):
                kernel[i + k, j + k] = np.exp(-(i**2 + j**2) / (2 * sigma**2))

        kernel = kernel / np.sum(kernel)  # normalize (K = 1)
        return kernel

    def convolve(image, kernel):
        k = kernel.shape[0] // 2
        padded = np.pad(image, k, mode="reflect")
        output = np.zeros_like(image)
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
                output[i, j] = np.sum(region * kernel)
        return output

    gaussian = gaussian_kernel(31, 5)
    blurred = convolve(f, gaussian)

    k_value = 4.5
    highboost = f + k_value * (f - blurred)
    highboost = np.clip(highboost, 0, 255)

    blurred_img = Image.fromarray(blurred.astype(np.uint8))
    highboost_img = Image.fromarray(highboost.astype(np.uint8))
    img.show(title="(a) Original Image")
    blurred_img.show(title="(b) Gaussian Blurred Image (31x31, σ=5)")
    highboost_img.show(title="(e) Highboost Filtered Image (k = 4.5)")

def sobel_gradient():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0342(a)(contact_lens_original).tif").convert("L")
    f = np.array(img, dtype=np.float32)

    sobel_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ], dtype=np.float32)

    sobel_y = np.array([
        [-1, -2, -1],
        [ 0,  0,  0],
        [ 1,  2,  1]
    ], dtype=np.float32)

    def convolve(image, kernel):
        k = kernel.shape[0] // 2
        padded = np.pad(image, k, mode="reflect")
        output = np.zeros_like(image)

        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
                output[i, j] = np.sum(region * kernel)

        return output

    gx = convolve(f, sobel_x)
    gy = convolve(f, sobel_y)

    gradient = np.abs(gx) + np.abs(gy)
    # Scale to [0,255] for display
    gradient = gradient / gradient.max() * 255
    gradient_img = Image.fromarray(gradient.astype(np.uint8))

    img.show(title="(a) Original Contact Lens Image")
    gradient_img.show(title="(b) Sobel Gradient Image")

def complete_laplacian_sobel_sharpening():
    img = Image.open("D:\Codes\DIP3E_CH03_Original_Images\DIP3E_Original_Images_CH03\Fig0343(a)(skeleton_orig).tif").convert("L")
    f = np.array(img, dtype=np.float32)

    def convolve(image, kernel):
        k = kernel.shape[0] // 2
        padded = np.pad(image, k, mode="reflect")
        out = np.zeros_like(image)
        for i in range(image.shape[0]):
            for j in range(image.shape[1]):
                region = padded[i:i+kernel.shape[0], j:j+kernel.shape[1]]
                out[i, j] = np.sum(region * kernel)
        return out

    lap_kernel = np.array([
        [0,  1, 0],
        [1, -4, 1],
        [0,  1, 0]
    ], dtype=np.float32)

    lap = convolve(f, lap_kernel)

    lap_scaled = (lap - lap.min()) / (lap.max() - lap.min()) * 255
    lap_img = Image.fromarray(lap_scaled.astype(np.uint8))

    sharpened_laplacian = f + lap
    sharpened_laplacian = np.clip(sharpened_laplacian, 0, 255)
    sharpened_laplacian_img = Image.fromarray(
        sharpened_laplacian.astype(np.uint8)
)

    sobel_x = np.array([
        [-1, 0, 1],
        [-2, 0, 2],
        [-1, 0, 1]
    ], dtype=np.float32)

    sobel_y = np.array([
        [-1, -2, -1],
        [ 0,  0,  0],
        [ 1,  2,  1]
    ], dtype=np.float32)

    gx = convolve(f, sobel_x)
    gy = convolve(f, sobel_y)
    sobel = np.abs(gx) + np.abs(gy)
    sobel = sobel / sobel.max() * 255

    sobel_img = Image.fromarray(sobel.astype(np.uint8))

    box = np.ones((5, 5), dtype=np.float32) / 25
    sobel_smooth = convolve(sobel, box)
    sobel_smooth_img = Image.fromarray(sobel_smooth.astype(np.uint8))

    mask = lap * sobel_smooth
    mask_scaled = (mask - mask.min()) / (mask.max() - mask.min()) * 255
    mask_img = Image.fromarray(mask_scaled.astype(np.uint8))

    sharpened = f + mask
    sharpened = np.clip(sharpened, 0, 255)
    sharpened_img = Image.fromarray(sharpened.astype(np.uint8))

    gamma = 0.5
    norm = sharpened / 255.0
    powerlaw = np.power(norm, gamma) * 255
    powerlaw_img = Image.fromarray(powerlaw.astype(np.uint8))

    img.show(title="(a) Original Image")
    lap_img.show(title="(b) Laplacian Image")
    sharpened_laplacian_img.show(title="(c) Sharpened Image (f + Laplacian)")
    sobel_img.show(title="(d) Sobel Gradient")
    sobel_smooth_img.show(title="(e) Smoothed Sobel (5x5)")
    mask_img.show(title="(f) Mask Image")
    sharpened_img.show(title="(g) Sharpened Image")
    powerlaw_img.show(title="(h) Final Power-law Result")


def main():
    #image_negative()
    #log_transformation()
    #gamma_correction_ramp()
    #gamma_correction_mri()
    #gamma_correction_aerial()
    #contrast_stretching_and_thresholding()
    #intensity_level_slicing()
    #bit_plane_slicing()
    #histogram_processing()
    #histogram_curves_only()
    #global_vs_local_histogram_equalization()
    #gaussian_lowpass_filtering()
    #gaussian_lpf_and_thresholding()
    #gaussian_vs_median_filtering()
    #laplacian_sharpening_with_scaled_laplacian()
    #highboost_filtering()
    #sobel_gradient()
    complete_laplacian_sobel_sharpening()

if __name__ == "__main__":
    main()


