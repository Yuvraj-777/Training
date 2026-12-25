no = [1,2,3,4,5,6,7]
print(no)
no.append(8) # add at the end opf the list
print(no)
no.extend([9,10]) # add multiple elements at the end
print(no)
no.insert(0,0) #here [index,value] we can insert the value at a specific place
print(no)
no.remove(0) #remove a elem,ent from the list
print(no)
remove = no.pop(5) #this will pop and then print that element
print("removed", remove)
no.reverse() #reverse the list
print(no)
no.sort() #sort the list 
print(no)
no.clear() #remove all elmement from the list
print(no)