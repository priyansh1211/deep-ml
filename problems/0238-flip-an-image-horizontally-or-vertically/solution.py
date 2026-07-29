import numpy as np

def flip_image(image, direction):
    """
    Flip an image horizontally or vertically.
    
    Args:
        image: 2D or 3D list/array representing a grayscale or RGB image
        direction: string, either 'horizontal' or 'vertical'
    
    Returns:
        Flipped image as a nested list, or -1 if input is invalid
    """
    # Your code here
    
    #step 1: validate that the direction string
    if direction not in ['horizontal', 'vertical']:
        return -1

    #step 2: convert the array to numpy array
    try:
        img_arr = np.asarray(image, dtype=np.float64)
    except:
        return -1
    
    #step 3: validate that the numpy array is a valid 2d or a 3d array
    if img_arr.ndim == 2:
        pass
    elif img_arr.ndim == 3:
        if img_arr.shape[2]!=3:
            return -1
    else:
        return -1

    #step 4: validate that the dimensions are not empty
    if img_arr.shape[0]==0 or img_arr.shape[1]==0:
        return -1
    
    #flip the image
    if direction == 'horizontal':
        flipped_img = np.flip(img_arr, axis = 1)
    if direction == 'vertical':
        flipped_img = np.flip(img_arr, axis = 0)

    return flipped_img.tolist()
    pass