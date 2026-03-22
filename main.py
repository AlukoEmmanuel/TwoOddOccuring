def printTwoOdd(arr, size):
    # 1. XOR all elements in the array
    # Identical pairs cancel out (a ^ a = 0)
    # xorof2 will hold (x ^ y), where x and y are the two odd-occurring numbers
    xorof2 = arr[0]
    for i in range(1, size):
        xorof2 = xorof2 ^ arr[i]

    # 2. Get the rightmost set bit of xorof2
    # This bit is set in xorof2 because x and y must differ at this bit position
    set_bit = xorof2 & ~(xorof2 - 1)

    # 3. Divide elements into two groups based on the set_bit
    x = 0
    y = 0
    for i in range(size):
        # Group 1: numbers having the bit set at this location
        if arr[i] & set_bit:
            x = x ^ arr[i]
        # Group 2: numbers not having the bit set
        else:
            y = y ^ arr[i]

    print(f"The two odd occurring numbers are: {x} and {y}")

# Example usage:
# arr = [12, 23, 34, 12, 12, 23, 12, 45]
# size = len(arr)
# printTwoOdd(arr, size)
