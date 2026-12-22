import numpy as np

def equalize_lut(img):
    h = [0] * 256
    for row in img:
        for pixel in row:
            h[pixel]+=1
    
    c = [0] * 256
    total = 0
    for v in range(256):
        total += h[v]  # add this box's count to total
        c[v] = total # store total in c at position v
    N = c[255]
    c = np.array(c)
    c_min = c[c != 0][0]
    
    if (N == c_min):
        return np.arange(256, dtype=np.uint8)

    lut = [0] * 256
    for v in range(256):
        if c[v] > 0:
            x = (c[v] - c_min)* 255/(N - c_min)
            lut[v] = int(x + 0.5)
    return np.array(lut, dtype = np.uint8)

def equalize_hist(img):
    lut = equalize_lut(img)
    return lut[img]
