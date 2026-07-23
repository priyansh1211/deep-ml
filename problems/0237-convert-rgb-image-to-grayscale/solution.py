import numpy as np

def rgb_to_grayscale(image):
    """
    Convert an RGB image to grayscale using luminosity method.
    
    Args:
        image: RGB image as list or numpy array of shape (H, W, 3)
               with values in range [0, 255]
    
    Returns:
        Grayscale image as 2D list with integer values,
        or -1 if input is invalid
    """
    # Write your code here

    # Step 1: Convert the input to a numpy array safely
    try:
        img_arr = np.array(image)
    except:
        return -1
    
    #step 2: validate the dimensions (shape must be exactly 3 items: H,W,3)
    if len(img_arr.shape) != 3 or img_arr.shape[2]!=3:
        return -1
    
    #step 3: validate that the dimensions are not empty
    if img_arr.shape[0] == 0 or img_arr.shape[1] == 0:
        return -1
    
    # step 4: check if any pixel value goes outside the range [0,255]
    if np.any(img_arr < 0) or np.any( img_arr > 255):
        return -1
    
    #step 5: Separate the Red, Green and Blue channels
    R = img_arr[:,:,0]
    G = img_arr[:,:,1]
    B = img_arr[:,:,2]

    # step 6: Apply the luminosity formula
    gray_matrix = (0.299 * R) + (0.587 * G) + (0.114 * B)

    rounded_gray = np.round(gray_matrix)

    return rounded_gray.tolist()
    pass