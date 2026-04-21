tup1 = (4, 3, 2, 2, -1, 18)
tup2 = (2, 4, 8, 8, 3, 2, 9)

# Function to multiply all numbers in a tuple
def tuple_product(t):
    product = 1          # Start with 1 because multiplying by 1 changes nothing
    for number in t:     # Go through each item in the tuple
        product = product * number
    return product

print("Product of tup1:", tuple_product(tup1))
print("Product of tup2:", tuple_product(tup2))
