'''
Assume vector of 3-D for this problem

override the _len_() method on vector of problem 5 to display the dimension of the vector
'''

class vector:
    def __init__(self,l):
        self.l=l

    def __len__(self):
        return len(self.l)
    
v1=vector([1,2,3])
print(len(v1))
