import numpy as np
from PIL import Image
import math
import matplotlib.pyplot as plt

def color_models_conversion():
    img = Image.open("D:\\Codes\\Image_PA\\Image_Lab6\\99-250x250.jpg").convert("RGB")
    img_array = np.array(img, dtype=np.uint8)
    rows, cols, _ = img_array.shape
    cyan = np.zeros((rows, cols), dtype=np.uint8)
    magenta = np.zeros((rows, cols), dtype=np.uint8)
    black = np.zeros((rows, cols), dtype=np.uint8)
    hue = np.zeros((rows, cols), dtype=np.uint8)
    saturation = np.zeros((rows, cols), dtype=np.uint8)
    intensity = np.zeros((rows, cols), dtype=np.uint8)

    for i in range(rows):
        for j in range(cols):
            R = img_array[i, j, 0] / 255.0
            G = img_array[i, j, 1] / 255.0
            B = img_array[i, j, 2] / 255.0
            C = 1 - R
            M = 1 - G
            K = min(C, M, 1 - B)

            cyan[i, j] = int(C * 255)
            magenta[i, j] = int(M * 255)
            black[i, j] = int(K * 255)
            
            num = 0.5 * ((R - G) + (R - B))
            den = math.sqrt((R - G) ** 2 + (R - B) * (G - B)) + 1e-6
            theta = math.acos(num / den)

            if B <= G:
                H = theta
            else:
                H = 2 * math.pi - theta

            H = H / (2 * math.pi)

            min_rgb = min(R, G, B)
            S = 1 - (3 * min_rgb / (R + G + B + 1e-6))
            I = (R + G + B) / 3

            hue[i, j] = int(H * 255)
            saturation[i, j] = int(S * 255)
            intensity[i, j] = int(I * 255)

    cyan_img = Image.fromarray(cyan)
    magenta_img = Image.fromarray(magenta)
    black_img = Image.fromarray(black)

    hue_img = Image.fromarray(hue)
    saturation_img = Image.fromarray(saturation)
    intensity_img = Image.fromarray(intensity)

   
    plt.figure(figsize=(10, 8))

    images = [
        img, cyan_img, magenta_img,
        black_img, hue_img, saturation_img, intensity_img
    ]

    titles = [
        "Original", "Cyan", "Magenta",
        "Black", "Hue", "Saturation", "Intensity"
    ]

    for i in range(len(images)):
        plt.subplot(3, 3, i + 1)
        if i == 0:
            plt.imshow(images[i])
        else:
            plt.imshow(images[i], cmap='gray')
        plt.title(titles[i])
        plt.axis('off')

    plt.tight_layout()
    plt.show()

def rgb_complement():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt

    img = Image.open("D:\\Codes\\Image_PA\\Image_Lab6\\99-250x250.jpg").convert("RGB")
    img_array = np.array(img, dtype=np.uint8)

    rows, cols, ch = img_array.shape

    complement = np.zeros((rows, cols, ch), dtype=np.uint8)

    for i in range(rows):
        for j in range(cols):
            R = img_array[i, j, 0]
            G = img_array[i, j, 1]
            B = img_array[i, j, 2]

            complement[i, j, 0] = 255 - R
            complement[i, j, 1] = 255 - G
            complement[i, j, 2] = 255 - B

    complement_img = Image.fromarray(complement)

    plt.figure(figsize=(8, 4))
    plt.subplot(1, 2, 1)
    plt.imshow(img)
    plt.title("Original RGB")
    plt.axis('off')
    plt.subplot(1, 2, 2)
    plt.imshow(complement_img)
    plt.title("RGB Complement")
    plt.axis('off')
    plt.tight_layout()
    plt.show()


def color_slicing():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt
    import math

    img = Image.open("D:\\Codes\\Image_PA\\Image_Lab6\\99-250x250.jpg").convert("RGB")
    img_array = np.array(img, dtype=np.uint8)

    rows, cols, _ = img_array.shape

    
    cube_slice = np.zeros((rows, cols, 3), dtype=np.uint8)
    sphere_slice = np.zeros((rows, cols, 3), dtype=np.uint8)

    Rc, Gc, Bc = 0.6863, 0.1608, 0.1922
    W = 0.2549
    radius = 0.1765

    for i in range(rows):
        for j in range(cols):
            R = img_array[i, j, 0] / 255.0
            G = img_array[i, j, 1] / 255.0
            B = img_array[i, j, 2] / 255.0

            
            if (abs(R - Rc) <= W/2 and
                abs(G - Gc) <= W/2 and
                abs(B - Bc) <= W/2):
                cube_slice[i, j] = img_array[i, j]
            else:
                cube_slice[i, j] = [128, 128, 128]  

           
            dist = math.sqrt((R - Rc)**2 + (G - Gc)**2 + (B - Bc)**2)
            if dist <= radius:
                sphere_slice[i, j] = img_array[i, j]
            else:
                sphere_slice[i, j] = [128, 128, 128]

    cube_img = Image.fromarray(cube_slice)
    sphere_img = Image.fromarray(sphere_slice)

   
    plt.figure(figsize=(8, 4))
    plt.subplot(1, 2, 1)
    plt.imshow(cube_img)
    plt.title("Cube Color Slicing")
    plt.axis('off')
    plt.subplot(1, 2, 2)
    plt.imshow(sphere_img)
    plt.title("Sphere Color Slicing")
    plt.axis('off')
    plt.tight_layout()
    plt.show()


def tone_color_correction():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt

    
    img_light = Image.open("D:\Codes\Image_PA\Image_Lab6\Screenshot 2026-03-17 194102.png").convert("RGB")
    img_dark = Image.open("D:\Codes\Image_PA\Image_Lab6\Screenshot 2026-03-17 194140.png").convert("RGB")

    
    img_dark = img_dark.resize(img_light.size)
    light_arr = np.array(img_light, dtype=np.uint8)
    dark_arr = np.array(img_dark, dtype=np.uint8)
    rows, cols, ch = light_arr.shape
    corrected_light = np.zeros((rows, cols, ch), dtype=np.uint8)
    corrected_dark = np.zeros((rows, cols, ch), dtype=np.uint8)

    gamma_light = 1.5
    gamma_dark = 0.5

    for i in range(rows):
        for j in range(cols):
            for k in range(3):
                r1 = light_arr[i, j, k] / 255.0
                r2 = dark_arr[i, j, k] / 255.0
                s1 = pow(r1, gamma_light)
                s2 = pow(r2, gamma_dark)
                corrected_light[i, j, k] = int(s1 * 255)
                corrected_dark[i, j, k] = int(s2 * 255)

    corr_light_img = Image.fromarray(corrected_light)
    corr_dark_img = Image.fromarray(corrected_dark)

    plt.figure(figsize=(10, 6))
    plt.subplot(2, 2, 1)
    plt.imshow(img_light)
    plt.title("Light Image")
    plt.axis('off')
    plt.subplot(2, 2, 2)
    plt.imshow(corr_light_img)
    plt.title("Corrected (Gamma > 1)")
    plt.axis('off')
    plt.subplot(2, 2, 3)
    plt.imshow(img_dark)
    plt.title("Dark Image")
    plt.axis('off')
    plt.subplot(2, 2, 4)
    plt.imshow(corr_dark_img)
    plt.title("Corrected (Gamma < 1)")
    plt.axis('off')
    plt.tight_layout()
    plt.show()
    
def color_balancing_cmyk():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt

    img = Image.open("D:\Codes\Image_PA\Image_Lab6\image.png").convert("RGB")
    arr = np.array(img, dtype=np.uint8)

    rows, cols, ch = arr.shape

    hb = np.zeros_like(arr)  
    lb = np.zeros_like(arr)  
    hc = np.zeros_like(arr)  
    lc = np.zeros_like(arr)  
    hm = np.zeros_like(arr)  
    lm = np.zeros_like(arr)  
    hy = np.zeros_like(arr) 
    ly = np.zeros_like(arr) 

    for i in range(rows):
        for j in range(cols):
            R = arr[i, j, 0] / 255.0
            G = arr[i, j, 1] / 255.0
            B = arr[i, j, 2] / 255.0

           
            hb_val = pow(R, 2), pow(G, 2), pow(B, 2)     
            lb_val = pow(R, 0.5), pow(G, 0.5), pow(B, 0.5)            
            hc_val = pow(R, 2), G, B        
            lc_val = pow(R, 0.5), G, B      
            hm_val = R, pow(G, 2), B
            lm_val = R, pow(G, 0.5), B           
            hy_val = R, G, pow(B, 2)
            ly_val = R, G, pow(B, 0.5)     
            hb[i, j] = [int(hb_val[0]*255), int(hb_val[1]*255), int(hb_val[2]*255)]
            lb[i, j] = [int(lb_val[0]*255), int(lb_val[1]*255), int(lb_val[2]*255)]
            hc[i, j] = [int(hc_val[0]*255), int(hc_val[1]*255), int(hc_val[2]*255)]
            lc[i, j] = [int(lc_val[0]*255), int(lc_val[1]*255), int(lc_val[2]*255)]
            hm[i, j] = [int(hm_val[0]*255), int(hm_val[1]*255), int(hm_val[2]*255)]
            lm[i, j] = [int(lm_val[0]*255), int(lm_val[1]*255), int(lm_val[2]*255)]
            hy[i, j] = [int(hy_val[0]*255), int(hy_val[1]*255), int(hy_val[2]*255)]
            ly[i, j] = [int(ly_val[0]*255), int(ly_val[1]*255), int(ly_val[2]*255)]

    imgs = [img,
            Image.fromarray(hb), Image.fromarray(lb),
            Image.fromarray(hc), Image.fromarray(lc),
            Image.fromarray(hm), Image.fromarray(lm),
            Image.fromarray(hy), Image.fromarray(ly)]

    titles = ["Original",
              "Heavy Black", "Light Black",
              "Heavy Cyan", "Light Cyan",
              "Heavy Magenta", "Light Magenta",
              "Heavy Yellow", "Light Yellow"]

    plt.figure(figsize=(12, 8))
    for i in range(len(imgs)):
        plt.subplot(3, 3, i+1)
        plt.imshow(imgs[i])
        plt.title(titles[i])
        plt.axis('off')
    plt.tight_layout()
    plt.show()

def rgb_channel_smoothing():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt

    img = Image.open("D:\Codes\Image_PA\Image_Lab6\o1z7p.jpg").convert("RGB")
    arr = np.array(img, dtype=np.uint8)

    rows, cols, ch = arr.shape
    R = arr[:, :, 0]
    G = arr[:, :, 1]
    B = arr[:, :, 2]

    R_s = np.zeros_like(R)
    G_s = np.zeros_like(G)
    B_s = np.zeros_like(B)

    for i in range(1, rows-1):
        for j in range(1, cols-1):
            sum_r = 0
            sum_g = 0
            sum_b = 0

            for m in range(-1, 2):
                for n in range(-1, 2):
                    sum_r += int(R[i+m, j+n])
                    sum_g += int(G[i+m, j+n])
                    sum_b += int(B[i+m, j+n])

            R_s[i, j] = int(sum_r / 9)
            G_s[i, j] = int(sum_g / 9)
            B_s[i, j] = int(sum_b / 9)

    R_img = Image.fromarray(R_s)
    G_img = Image.fromarray(G_s)
    B_img = Image.fromarray(B_s)

    plt.figure(figsize=(10, 6))
    plt.subplot(2, 2, 1)
    plt.imshow(img)
    plt.title("Original")
    plt.axis('off')
    plt.subplot(2, 2, 2)
    plt.imshow(R_img, cmap='gray')
    plt.title("Red Smoothed")
    plt.axis('off')
    plt.subplot(2, 2, 3)
    plt.imshow(G_img, cmap='gray')
    plt.title("Green Smoothed")
    plt.axis('off')
    plt.subplot(2, 2, 4)
    plt.imshow(B_img, cmap='gray')
    plt.title("Blue Smoothed")
    plt.axis('off')
    plt.tight_layout()
    plt.show()

def laplacian_rgb_hsi_sharpening():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt
    import math

    img = Image.open("D:\Codes\Image_PA\Image_Lab6\o1z7p.jpg").convert("RGB")
    arr = np.array(img, dtype=np.float32)

    rows, cols, ch = arr.shape

    
    kernel = [[0, -1, 0],
              [-1, 4, -1],
              [0, -1, 0]]

    lap_rgb = np.zeros_like(arr)
    sharp_rgb = np.zeros_like(arr)

    for c in range(3):
        for i in range(1, rows-1):
            for j in range(1, cols-1):
                s = 0
                for m in range(-1, 2):
                    for n in range(-1, 2):
                        s += arr[i+m, j+n, c] * kernel[m+1][n+1]

                lap_rgb[i, j, c] = s
                sharp_rgb[i, j, c] = arr[i, j, c] - s

    sharp_rgb = np.clip(sharp_rgb, 0, 255)

    
    H = np.zeros((rows, cols))
    S = np.zeros((rows, cols))
    I = np.zeros((rows, cols))

    for i in range(rows):
        for j in range(cols):
            R = arr[i, j, 0] / 255.0
            G = arr[i, j, 1] / 255.0
            B = arr[i, j, 2] / 255.0

            num = 0.5 * ((R-G) + (R-B))
            den = math.sqrt((R-G)**2 + (R-B)*(G-B)) + 1e-6
            theta = math.acos(num / den)

            if B <= G:
                h = theta
            else:
                h = 2*math.pi - theta

            H[i, j] = h
            min_rgb = min(R, G, B)
            S[i, j] = 1 - (3*min_rgb/(R+G+B+1e-6))
            I[i, j] = (R+G+B)/3

   
    I_lap = np.zeros_like(I)
    I_sharp = np.zeros_like(I)

    for i in range(1, rows-1):
        for j in range(1, cols-1):
            s = 0
            for m in range(-1, 2):
                for n in range(-1, 2):
                    s += I[i+m, j+n] * kernel[m+1][n+1]

            I_lap[i, j] = s
            I_sharp[i, j] = I[i, j] - s

    I_sharp = np.clip(I_sharp, 0, 1)

    rgb_hsi = np.zeros_like(arr)

    for i in range(rows):
        for j in range(cols):
            h = H[i, j]
            s = S[i, j]
            ii = I_sharp[i, j]

            if 0 <= h < 2*math.pi/3:
                B = ii*(1-s)
                R = ii*(1 + (s*math.cos(h)/math.cos(math.pi/3 - h)))
                G = 3*ii - (R+B)
            elif 2*math.pi/3 <= h < 4*math.pi/3:
                h = h - 2*math.pi/3
                R = ii*(1-s)
                G = ii*(1 + (s*math.cos(h)/math.cos(math.pi/3 - h)))
                B = 3*ii - (R+G)
            else:
                h = h - 4*math.pi/3
                G = ii*(1-s)
                B = ii*(1 + (s*math.cos(h)/math.cos(math.pi/3 - h)))
                R = 3*ii - (G+B)

            rgb_hsi[i, j, 0] = R*255
            rgb_hsi[i, j, 1] = G*255
            rgb_hsi[i, j, 2] = B*255

    rgb_hsi = np.clip(rgb_hsi, 0, 255)

  
    diff = np.abs(sharp_rgb - rgb_hsi)
    diff_min = diff.min()
    diff_max = diff.max()
    diff = (diff - diff_min) / (diff_max - diff_min + 1e-6)
    diff = (diff * 255).astype(np.uint8)

    sharp_rgb = sharp_rgb.astype(np.uint8)
    rgb_hsi = rgb_hsi.astype(np.uint8)
    diff = diff.astype(np.uint8)

    plt.figure(figsize=(12,4))
    plt.subplot(1,4,1)
    plt.imshow(img)
    plt.title("Original")
    plt.axis("off")
    plt.subplot(1,4,2)
    plt.imshow(sharp_rgb)
    plt.title("RGB Sharpening")
    plt.axis("off")
    plt.subplot(1,4,3)
    plt.imshow(rgb_hsi)
    plt.title("HSI Intensity Sharpening")
    plt.axis("off")
    plt.subplot(1,4,4)
    plt.imshow(diff)
    plt.title("Difference (a - b)")
    plt.axis("off")
    plt.tight_layout()
    plt.show()

def rgb_gaussian_noise():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt

    img = Image.open("D:\Codes\Image_PA\Image_Lab6\o1z7p.jpg").convert("RGB")
    arr = np.array(img, dtype=np.float32)

    rows, cols, ch = arr.shape

    R = arr[:, :, 0]
    G = arr[:, :, 1]
    B = arr[:, :, 2]

    mean = 0
    std = 28

    noise_R = np.random.normal(mean, std, (rows, cols))
    noise_G = np.random.normal(mean, std, (rows, cols))
    noise_B = np.random.normal(mean, std, (rows, cols))
    Rn = R + noise_R
    Gn = G + noise_G
    Bn = B + noise_B

    Rn = np.clip(Rn, 0, 255).astype(np.uint8)
    Gn = np.clip(Gn, 0, 255).astype(np.uint8)
    Bn = np.clip(Bn, 0, 255).astype(np.uint8)

    combined = np.zeros((rows, cols, 3), dtype=np.uint8)
    combined[:, :, 0] = Rn
    combined[:, :, 1] = Gn
    combined[:, :, 2] = Bn

    R_img = Image.fromarray(Rn)
    G_img = Image.fromarray(Gn)
    B_img = Image.fromarray(Bn)
    combined_img = Image.fromarray(combined)

    plt.figure(figsize=(10, 6))
    plt.subplot(2, 2, 1)
    plt.imshow(R_img, cmap='gray')
    plt.title("Red with Gaussian Noise")
    plt.axis('off')
    plt.subplot(2, 2, 2)
    plt.imshow(G_img, cmap='gray')
    plt.title("Green with Gaussian Noise")
    plt.axis('off')
    plt.subplot(2, 2, 3)
    plt.imshow(B_img, cmap='gray')
    plt.title("Blue with Gaussian Noise")
    plt.axis('off')
    plt.subplot(2, 2, 4)
    plt.imshow(combined_img)
    plt.title("Combined RGB Image")
    plt.axis('off')
    plt.tight_layout()
    plt.show()   

def salt_pepper_hsi():
    import numpy as np
    from PIL import Image
    import matplotlib.pyplot as plt
    import random
    import math

    img = Image.open("D:\Codes\Image_PA\Image_Lab6\o1z7p.jpg").convert("RGB")
    arr = np.array(img, dtype=np.uint8)

    rows, cols, ch = arr.shape

    noisy = arr.copy()

    
    prob = 0.3  

    for i in range(rows):
        for j in range(cols):
            r = random.random()
            if r < prob/2:
                noisy[i, j, 1] = 0       
            elif r < prob:
                noisy[i, j, 1] = 255     

    
    H = np.zeros((rows, cols))
    S = np.zeros((rows, cols))
    I = np.zeros((rows, cols))

    for i in range(rows):
        for j in range(cols):
            R = noisy[i, j, 0] / 255.0
            G = noisy[i, j, 1] / 255.0
            B = noisy[i, j, 2] / 255.0

            num = 0.5 * ((R-G) + (R-B))
            den = math.sqrt((R-G)**2 + (R-B)*(G-B)) + 1e-6
            theta = math.acos(num / den)

            if B <= G:
                h = theta
            else:
                h = 2*math.pi - theta

            H[i, j] = h / (2*math.pi)

            min_rgb = min(R, G, B)
            S[i, j] = 1 - (3*min_rgb/(R+G+B+1e-6))
            I[i, j] = (R+G+B)/3


    H_img = (H * 255).astype(np.uint8)
    S_img = (S * 255).astype(np.uint8)
    I_img = (I * 255).astype(np.uint8)

    noisy_img = Image.fromarray(noisy)
    H_img = Image.fromarray(H_img)
    S_img = Image.fromarray(S_img)
    I_img = Image.fromarray(I_img)

    plt.figure(figsize=(12, 6))
    plt.subplot(2, 3, 1)
    plt.imshow(img)
    plt.title("Original")
    plt.axis('off')
    plt.subplot(2, 3, 2)
    plt.imshow(noisy_img)
    plt.title("Salt & Pepper (Green Channel)")
    plt.axis('off')
    plt.subplot(2, 3, 4)
    plt.imshow(H_img, cmap='gray')
    plt.title("Hue")
    plt.axis('off')
    plt.subplot(2, 3, 5)
    plt.imshow(S_img, cmap='gray')
    plt.title("Saturation")
    plt.axis('off')
    plt.subplot(2, 3, 6)
    plt.imshow(I_img, cmap='gray')
    plt.title("Intensity")
    plt.axis('off')
    plt.tight_layout()
    plt.show()


def main():
   #color_models_conversion()
   #rgb_complement()
   #color_slicing()
   #tone_color_correction()
   #color_balancing_cmyk()
   #rgb_channel_smoothing()
   #laplacian_rgb_hsi_sharpening()
   #rgb_gaussian_noise()
    salt_pepper_hsi()

if __name__ == "__main__":
    main()