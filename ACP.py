def product_of_tuple(tup):
    product = 1
    for num in tup:
        product *= num
    return product
# Example usage
my_tuple = (1, 2, 3, 4)
result = product_of_tuple(my_tuple)
print("The product of the tuple is:", result)