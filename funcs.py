print ("LIST FUNCTIONS")


#original list
ls= [10,20,30,40,50]
print ("original list",ls)
 
#append function
ls.append(60)
print ("after append",ls)

#extend function
ls.extend([70,80,90])
print ("after extend",ls)

#insert function
ls.insert(2,25)
print ("after insert",ls)

#remove function
ls.remove(30)
print ("after remove",ls)


#cnt function
x = ls.count(40)
print ("count",x)

#pop function
ls.pop()
print ("after pop",ls)

#pop function wt index
ls.pop(3)
print ("after pop with index",ls)

#max function 
print ("max value",max(ls))

#min function 
print ("min value",min(ls))

#sort function
h= ls.sort()
print ("after sort",h)

#pop function wt index
g= ls.copy()
print ("copy",g)

#pop function wt index
y = len(ls)
print("length",y)

#reverse
ls.reverse()
print("Reverse list",ls)

# tuple 
t = (10,20,30,40,50)
print("Tuple Given is ",t)

if 20 in ls:
    print("index(20) : ",ls.index(20))
else:
    print("20 not in list")