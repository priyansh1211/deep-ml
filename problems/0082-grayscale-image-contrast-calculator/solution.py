import numpy as np

def calculate_contrast(img) -> int:
    """
    Calculate the contrast of a grayscale image.
    Args:
        img (numpy.ndarray): 2D array representing a grayscale image with pixel values between 0 and 255.
    """
    # Your code here

    #convert the img to numpy image
    try:
        np_img = np.array(img, dtype=float)
    except(ValueError, TypeError):
        return -1
    
    # check if the image is empty
    if np_img.size == 0:
        return -1
    
    # check if the image's dimensions are valid
    if np_img.ndim!=2:
        return -1
    
    # check if the values are not going out of 255
    if np.any(np_img < 0) or np.any(np_img > 255):
        return -1
    
    maximum = np.max(np_img)
    minimum = np.min(np_img)
    contrast = maximum - minimum
    return int(contrast)
