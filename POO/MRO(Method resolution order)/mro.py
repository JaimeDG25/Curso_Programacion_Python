

class P():
    def hablar(self):
        #pass
        print("hola desde Principal")

class U(P):
    def hablar(self):
        #pass
        print("El otro intento")

class A(P):
    def hablar(self):
        #pass
        print ("hola desde A")

class B(A):
    def hablar(self):
        #pass
        print ("hola desde B")

class F(P):
    def hablar(self):
        #pass
        print ("hola desde F")

class C(F):
    def hablar(self):
        #pass
        print ("hola desde C")

class D(B,C):
    def hablar(self):
        #pass
        print ("hola desde D")

class End(D):
    def hablar(self):
        #pass
        print("EL FINAL")

Final = End()
print(End.mro())
F.hablar(Final)
