def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    """
    Transpose a 2D matrix by swapping rows and columns.
    
    Args:
        a: A 2D matrix of shape (m, n)
    
    Returns:
        The transposed matrix of shape (n, m)
    """
    # Your code here
    rows = len(a)
    cols = len(a[0])

    result = []
    for r in range(cols):         # one new row for each old column
        new_row = []
        for c in range(rows):     # go down that column
            new_row.append(a[c][r])
        result.append(new_row)
    return result