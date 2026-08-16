def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
	# Return a list where each element is the dot product of a row of 'a' with 'b'.
	# If the number of columns in 'a' does not match the length of 'b', return -1.
	pass
	if len(a[0]) != len(b):
		return -1
    
	result = []
	
	for row in a:
		ans = 0
		for i in range(len(row)):
			ans += row[i] * b[i]
		result.append(ans)
	
	return result