my_list = []
print('My List:',my_list)

my_list.append(10)
my_list.append(20)
my_list.append(30)      
my_list.append(40)
print('My List :',my_list)

my_list.insert(1,15)
print('My List :',my_list)

my_list.extend([50,60,70])
print('My List :',my_list)

my_list.remove(70)
print('My List :',my_list)
#my_list.pop() - removes  the last item if no index is specified

my_list.sort()
print('My List :',my_list)


index_of_30 = my_list.index(30)
print('Index of 30:',index_of_30)



