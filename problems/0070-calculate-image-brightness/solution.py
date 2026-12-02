import numpy as np
def calculate_brightness(img):
    # Write your code here
    try:
        np_img = np.array(img, dtype=float)
    except(ValueError, TypeError):
        return -1
    
    # Check if the image matrix is empty
    if np_img.size == 0:
        return -1

    # if the rows in the matrix have inconsistent length
    if np.any((np_img < 0) | (np_img > 255)):
        return -1
    
    summation = np.sum(np_img)
    average = summation/np_img.size
    return average
