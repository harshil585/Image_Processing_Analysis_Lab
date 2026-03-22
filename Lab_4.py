import numpy as np
import matplotlib.pyplot as plt

def basis_generation():
    #Generate and display tiled 8×8 DFT basis functions (real part).
    #The 8×8 basis functions are computed using cos(2π(ux/8 + vy/8)). We
    #build one 8×8 block per frequency pair (u, v) and tile the blocks into
    #a 64×64 image so the full set can be visualized at once.
    M = N = 8
    basis_img = np.zeros((64, 64))  # final image containing all 8x8 blocks
    # For every frequency pair (u, v) compute its 8x8 spatial block
    for u in range(M):
        for v in range(N):
            block = np.zeros((8, 8))
            for x in range(8):
                for y in range(8):
                    # Real part of complex DFT basis: cos(2π(ux/8 + vy/8))
                    block[x, y] = np.cos(2 * np.pi * ((u * x) / 8 + (v * y) / 8))
            # Place this 8x8 block in the correct tile of the 64x64 image
            basis_img[u*8:(u+1)*8, v*8:(v+1)*8] = block
    # Display the tiled basis functions
    plt.figure(figsize=(6, 6))
    plt.imshow(basis_img, cmap='gray')
    plt.title("8×8 2-D DFT Basis (Real Part)")
    plt.axis('off')
    plt.show()
def rectangle_image(x0, y0, w, h):
    #Create a 64×64 binary image with a filled rectangle.
    #Parameters:
    #x0, y0: top-left coordinates (row, column) of the rectangle
    #w, h: width (columns) and height (rows) of the rectangle
    #Note: indexing uses img[row, column] so x0 corresponds to rows and y0
    #to columns. No bounds checking is performed here (this script assumes
    #reasonable interactive input).
    img = np.zeros((64, 64))
    # Fill the rectangle area with ones
    img[x0:x0+h, y0:y0+w] = 1
    return img
def dft2d(img):
    #Compute the 2-D DFT using direct summation (O(N^4) complexity).
    #This is an explicit implementation of the DFT definition:
    # F[u, v] = sum_{x,y} f[x,y] * e^{-j 2π (u x / M + v y / N)}
    #It returns a complex-valued array of the same shape as the input.
    M, N = img.shape
    F = np.zeros((M, N), dtype=complex)
    # Nested loops over frequency indices (u, v)
    for u in range(M):
        for v in range(N):
            s = 0
            # Accumulate contribution from every spatial sample (x, y)
            for x in range(M):
                for y in range(N):
                    angle = -2 * np.pi * ((u * x) / M + (v * y) / N)
                    # Use cos+jsin to form the complex exponential
                    s += img[x, y] * (np.cos(angle) + 1j * np.sin(angle))
            F[u, v] = s
    return F
def image_centered(img):
    #Multiply image by (-1)^{x+y} to center the zero-frequency.
    #Multiplying by (-1)^{x+y} shifts the spatial domain image so that the
    #DFT's zero-frequency (DC) component moves to the center of the spectrum
    #(this is equivalent to a frequency shift in the Fourier domain).
    M, N = img.shape
    centered = np.zeros_like(img)
    for x in range(M):
        for y in range(N):
            # Alternating sign multiplication: flips every other pixel
            centered[x, y] = img[x, y] * ((-1) ** (x + y))
    return centered
if _name_ == "_main_":
    basis_generation() # Step 1: DFT Basis
    # Step 2: Rectangle Input
    x0 = int(input("Enter top-left x coordinate: "))
    y0 = int(input("Enter top-left y coordinate: "))
    w  = int(input("Enter rectangle width: "))
    h  = int(input("Enter rectangle height: "))
    img = rectangle_image(x0, y0, w, h)
    plt.figure()
    plt.imshow(img, cmap='gray')
    plt.title("Binary Rectangle Image")
    plt.axis('off')
    plt.show()
    # Step 3: DFT of Original Image
    F = dft2d(img)
    mag = np.log(1 + np.abs(F))
    plt.figure()
    plt.imshow(mag, cmap='gray')
    plt.title("2-D DFT Magnitude (Uncentered)")
    plt.axis('off')
    plt.show()
    # Step 4: Centered DFT
    img_centered = image_centered(img)  # use helper to shift image so DC appears at center
    F_centered = dft2d(img_centered)
    mag_centered = np.log(1 + np.abs(F_centered))  # log scale for display
    plt.figure()
    plt.imshow(mag_centered, cmap='gray')
    plt.title("2-D DFT Magnitude (Centered)")
    plt.axis('off')
    plt.show()