def bubble_Sort(l):
  # currmax=0
   for j in range(len(l)-1):
    for i in range(len(l)-1):
        if(l[i]>l[i+1]):
          l[i],l[i+1]=l[i+1],l[i]
          
        for i in l:
         print(i,end=" ")
        print("\n")  // 4 space back 
l=[1,3,4,2,0]
bubble_Sort(l)
print(l)
