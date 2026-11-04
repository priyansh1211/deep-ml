import numpy as np

def zero_pad_image(img, pad_width):
    """
    Add zero padding around a grayscale image.
    
    Args:
        img: 2D list or numpy array of pixel values
        pad_width: integer number of pixels to pad on each side
    
    Returns:
        Padded image as 2D list with integer values,
        or -1 if input is invalid
    """
    # Write your code here

    #step 1: convert the array to numpy array
    try:
        img_arr = np.array(img, dtype=np.float64)
    except:
        return -1
    
    #step 2: validate that the input is a valid 2d array
    if img_arr.ndim != 2:
        return -1

    #step 3: validate that the dimensions are not empty
    if img_arr.shape[0] == 0 or img_arr.shape[1]==0:
        return -1
    
    #step 4: validate that pad_width is a positive integer
    if not isinstance(pad_width, int) or pad_width < 0:
        return -1
    
    new_height = img_arr.shape[0] + 2 * pad_width
    new_width = img_arr.shape[1] + 2 * pad_width

    padded_arr = np.zeros((new_height, new_width), dtype = int)

    if pad_width > 0:
        padded_arr[
            pad_width : pad_width + img_arr.shape[0],
            pad_width : pad_width + img_arr.shape[1]
        ] = img_arr.astype(int)
    
    else:
        padded_arr = img_arr.astype(int)

    return padded_arr.tolist()
    pass