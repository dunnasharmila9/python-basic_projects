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

