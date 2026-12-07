class A:
    def f1(self):
        print("f1 works")

    def f2(self):
        print("f2 works")

    def  show(self):
            print("in A show")

# single level inhereitence
class B: #(A)
    def f3(self):
        print("f3 works")

    def f4(self):
        print("f4 works")

    def  show(self):
        print("in B show")
#multi level inheritance
class C(B,A):
    def f5(self):
        print("f5 works")
    # def  show(self):
    #         print("in C show")

# obj1 = B() #for single inheritnac e
obj1 = C()
# obj1.f1()
obj1.show()

# Multiple inheritance
#method Resolution Order(MRO)