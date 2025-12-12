import ctypes
class meralist:
    def __init__(self):
        self.size = 1
        self.n = 0
        #create a ctype array with size = self.size
        self.A = self.__make_Array(self.size)

    def __len__(self):
        return self.n
    
    def __str__(self):
        result =''
        for i in range(self.n):
            result = result + str(self.A[i])+ ','
        return '[' + result + ']'
     
     #indexing [0]
    def __getitem__(self,index):
        if 0<=index< self.n:
          return self.A[index]
        else:
            return 'indexError-index out of range'
    #append item
    def append(self,item):
        if self.n == self.size:

            #resize
            self.__resize(self.size*2)

        #append
        self.A[self.n] = item
        self.n= self.n+1

    #pop
    def pop(self):
        if self.n==0:
            return 'empty list'
        print(self.A[self.n-1])
        self.n=self.n-1

    #clear
    def clear(self):
        self.n=0
        self.size=1

    #find
    def find(self,item):
        for i in range(self.n):
            if self.A[i]==item:
                return 1
            
            return 'ValueError - not in list'
        
    #insert
    


    def __resize(self,new_capacity):
        #create a new array with new capacity
        B = self.__make_Array(new_capacity)
        self.size = new_capacity
        #copy the content of A to B
        for i in range(self.n):
            B[i] = self.A[i]
        #reassing a A
        self.A = B

    
    def __make_Array(self,capacity):
        #create a c type array (static ,referantial) with size capacity
        return (capacity*ctypes.py_object)


L = [30,2,20,50]
# L.append('aman')
# L.append(90)
# L.pop()
# L.clear()

print(L.index(2))
#Append
# L = meralist()