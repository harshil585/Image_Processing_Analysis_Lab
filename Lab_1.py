import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

#Making any imaage into square shape for Sampling
def makesquare(img):
    h, w, c = img.shape
    side = min(h, w)
    y_start = (h - side) // 2
    x_start = (w - side) // 2
    return img[y_start:y_start+side, x_start:x_start+side]

# Converting RGB Image into GrayScale Image for Quantization
def colourtogray(colourimage):
    h = colourimage.shape[0]
    w = colourimage.shape[1]
    grayimage=np.zeros((h,w),dtype=np.uint8)
    for i in range(h):
        for j in range(w):
            r = colourimage[i][j][0]
            g = colourimage[i][j][1]
            b = colourimage[i][j][2]
           
            grayvalue = int(0.299*r + 0.587*g + 0.114*b)
            grayimage[i][j] = grayvalue
    return grayimage
 
#Quantization of GrayScale Image according to different Intensity levels
def quantizegrayimage(grayimage,bits):
    h = grayimage.shape[0]
    w = grayimage.shape[1]
    levels = 1
    for i in range(bits):
        levels = levels * 2   
    step = 256 // levels
    quantizedimage = np.zeros((h, w), dtype=np.uint8)
    for i in range(h):
        for j in range(w):
            old = grayimage[i][j]
            new = (old//step)*step
            quantizedimage[i][j] = new
    return quantizedimage

#Sampling using Nearest Neighbour
def samplingimage(img, newheight, newwidth):
    originalheight = img.shape[0]
    originalwidth = img.shape[1]
    channels = img.shape[2]
    newimg = np.zeros((newheight, newwidth, channels), dtype=np.uint8)
    rowreq = originalheight / newheight
    colreq = originalwidth / newwidth
    for i in range(newheight):
        for j in range(newwidth):
            newrow = int(i * rowreq)
            newcol = int(j * colreq)
            if newrow >= originalheight:
                newrow = originalheight - 1
            if newcol >= originalwidth:
                newcol = originalwidth - 1
            for k in range(channels):
                newimg[i][j][k] = img[newrow][newcol][k]
    return newimg

#Header with first two bits sampling and last two bits quantization level
def createheader(resolution, intensity):
    header = 0
    
    header = header + (resolution << 2)
    header = header + intensity
    return header

#Decoding the binary file having image as binary format
def decodeimage(filename, resolutiontable):
    f = open(filename, "rb")
    data = f.read()
    f.close()
    
    header = data[0]
   
    resolution = (header >> 2) & 3
    intensity = header & 3
    print("Decoded resolution index:", resolution)
    print("Decoded bit depth index:", intensity)
   
    h = resolutiontable[resolution][0]
    w = resolutiontable[resolution][1]
    decodedimage = np.zeros((h, w), dtype=np.uint8)
    pixel_data = data[1:]  
    idx = 0
    for i in range(h):
        for j in range(w):
            decodedimage[i][j] = pixel_data[idx]
            idx = idx + 1
    return decodedimage, resolution, intensity


def main():
   
    img_path = input("Enter image path: ")
    img = Image.open(img_path)
    colourimage = np.array(img)

    
    squareimg = makesquare(colourimage)

   
    resolutiontable = {
        0: (100, 100),
        1: (200, 200),
        2: (400, 400),
        3: (800, 800)
    }

    print("Select resolution:")
    print("0 : 100x100")
    print("1 : 200x200")
    print("2 : 400x400")
    print("3 : 800x800")
    res_index = int(input("Enter choice: "))

    newh, neww = resolutiontable[res_index]
    sampledimage = samplingimage(squareimg, newh, neww)

    
    grayimage = colourtogray(sampledimage)

    
    print("Select intensity resolution:")
    print("0 : 1 bit")
    print("1 : 2 bits")
    print("2 : 4 bits")
    print("3 : 8 bits")
    bit_index = int(input("Enter choice: "))

    bitdepthtable = {
        0: 1,
        1: 2,
        2: 4,
        3: 8
    }

    bits = bitdepthtable[bit_index]
    quantizedimage = quantizegrayimage(grayimage, bits)

    
    header = createheader(res_index, bit_index)
    print("Header (binary):", format(header, '04b'))

    
    filename = "encoded_image.bin"
    f = open(filename, "wb")
    f.write(header.to_bytes(1, byteorder="big"))
    f.write(quantizedimage.flatten().tobytes())
    f.close()
   
    decodedimage, r_dec, b_dec = decodeimage(filename, resolutiontable)
    
    plt.figure(figsize=(10, 8))
    plt.title("Original Image")
    plt.imshow(colourimage)
    plt.axis("off")
    plt.show()


    plt.figure(figsize=(10, 8))
    plt.title("Quantized Image")
    plt.imshow(quantizedimage, cmap="gray")
    plt.axis("off")
    plt.show()

    plt.figure(figsize=(10, 8))
    plt.title("Decoded Image")
    plt.imshow(decodedimage, cmap="gray")
    plt.axis("off")
    plt.show()


if __name__ == "__main__":
    main()
