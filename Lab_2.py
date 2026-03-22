import numpy as np
from PIL import Image
import math
import matplotlib.pyplot as plt

#Matrix Multiplication
def matmul(A, B):
    
    result = [[0]*len(B[0]) for _ in range(len(A))]
    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                result[i][j] += A[i][k] * B[k][j]
    return result

#handles gaps after transformation
def inverse_affine(M):
    
    a, b, translation_x = M[0]
    c, d, translation_y = M[1]

    det = a*d - b*c
    if det == 0:
        raise ValueError("Inverse not Possible")

    return [
        [ d/det, -b/det, (b*translation_y - d*translation_x)/det ],
        [ -c/det, a/det, (c*translation_x - a*translation_y)/det ],
        [ 0, 0, 1 ]
    ]


#Scaling Matrix controls horizontal and vertical scaling
def scaling_matrix(scaling_x, scaling_y):
    return [[scaling_x, 0, 0],
            [0, scaling_y, 0],
            [0, 0, 1]]

#Rotation Matrix which rotates about the origin
def rotation_matrix(theta):
    rad = math.radians(theta)
    return [[math.cos(rad), -math.sin(rad), 0],
            [math.sin(rad),  math.cos(rad), 0],
            [0, 0, 1]]

#Translation Matrix shifts along x ang y axis
def translation_matrix(translation_x, translation_y):
    return [[1, 0, translation_x],
            [0, 1, translation_y],
            [0, 0, 1]]

#Shearing Matrix gives horizontal and vertical shear
def shear_matrix(shear_x, shear_y):
    return [[1, shear_x, 0],
            [shear_y, 1, 0],
            [0, 0, 1]]


#Affine Transformation:
def affine_transform(image, M):
    img = np.array(image)
    h, w, c = img.shape

    output = np.zeros_like(img)
    inv_M = inverse_affine(M)

    for y in range(h):
        for x in range(w):
            src = matmul(inv_M, [[x], [y], [1]])
            src_x = int(round(src[0][0]))
            src_y = int(round(src[1][0]))

            if 0 <= src_x < w and 0 <= src_y < h:
                output[y, x, :] = img[src_y, src_x, :]

    return output



img_path = input("Enter image path: ")
image = Image.open(img_path).convert("RGB")

scaling_x = float(input("Enter horizontal scaling factor: "))
scaling_y = float(input("Enter vertical scaling factor: "))
theta = float(input("Enter rotation angle (degrees): "))
translation_x = float(input("Enter horizontal translation: "))
translation_y = float(input("Enter vertical translation: "))
shear_x = float(input("Enter horizontal shear factor: "))
shear_y = float(input("Enter vertical shear factor: "))

S  = scaling_matrix(scaling_x, scaling_y)
R  = rotation_matrix(theta)
Sh = shear_matrix(shear_x, shear_y)
T  = translation_matrix(translation_x, translation_y)

# Combined affine matrix
#Scaling then shearing then rotation and lastly translation
M = matmul(T, matmul(R, matmul(Sh, S)))

output = affine_transform(image, M)

#Display Image using Matplot
plt.figure(figsize=(10, 5))

plt.subplot(1, 2, 1)
plt.title("Original RGB Image")
plt.imshow(image)
plt.axis("off")

plt.subplot(1, 2, 2)
plt.title("Affine Transformed RGB Image")
plt.imshow(output)
plt.axis("off")

plt.tight_layout()
plt.show()

