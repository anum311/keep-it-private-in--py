class myClass:
    __privateVar = 27

    def __priMeth(self):
        print("I am inside class myClass")

    def hello(self):
        print("Private variable value: ", myClass.__privateVar)

foo = myClass()
foo.hello()
foo._priMeth()

