# Question 5: Tuple Extractor and Swapper
# Write a function swap_extremes(data_tuple)
# that swaps the first and last elements of the tuple
# and returns the resulting tuple.
#
# Example 1:
# Input: swap_extremes((1, 2, 3, 4))
# Output: (4, 2, 3, 1)
#
# Example 2:
# Input: swap_extremes((10, 20, 30))
# Output: (30, 20, 10)
def SwapExtremes(tuple_data):
    list_data=list(tuple_data)
    list_data[0],list_data[-1]=list_data[-1],list_data[0]
    return tuple(list_data)
t=[]
n=int(input("Enter the length of the tuple:"))
for i in range(n):
    e=int(input())
    t.append(e)
t=tuple(t)    
result=SwapExtremes(t)    
print("modified tuple:",result)

