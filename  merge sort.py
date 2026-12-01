# Step 1: divide data into seprate lists until all the elements in the list are indivdidual lists
# Step 2: sort your list 
# Setp 3: continue merging and sorting until the list is compeated into one full sorted lists

lists = [6,5,3,7,4,8,1,2]

def merge(lists,l,mid,h):
    lists2 = []
    start=l
    start2=mid+1      
    while start <= mid and start2 <=h:
        if lists[start] < lists[start2]:
            lists2.append(lists[start])
            start=start+1
        else:
            lists2.append(lists[start2])
            start2=start2+1 
    while start <=mid:
        lists2.append(lists[start])
        start=start+1
    while start2 <= h :
        lists2.append(lists[start2])
        start2=start2+1
    i=0
    for j in range (l,h+1):
        lists[j]=lists2[i]
        i=i+1


def divide(lists,l,h):
    if l < h:
        mid=(l+h)//2
        divide(lists,l,mid)
        divide(lists,mid+1,h)
        merge(lists,l,mid,h)

divide(lists,0,len(lists)-1)
print(lists)