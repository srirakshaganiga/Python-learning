def c(a,b):
    def g():
        print (a+b)
    def s():
        print (a-b)
    s()
    g()
c(10,20)