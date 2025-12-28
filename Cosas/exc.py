import numpy as np
print("Método de Bairstow")
print("El polinomio debe ser de la forma P(x)= A(0)X^n + A(1)X^(n-1) + ... A(n-1)X + A(n)");
n=int(input('Ingrese el grado del polinomio = '));
A=np.empty(n+1,dtype=float)
B=np.empty(n+1,dtype=float)
for i in np.arange(n+1):
    A[i] = float(input(f"ingrese el coeficiente de A({i}) = "))
r=float(input('ingrese valor inicial de r = '))
s=float(input('ingrese valor inicial de s = '))
errorSolicitado=float(input('Ingrese el valor del error = '))
B[0]=A[0]
cont=int(0)
errorPaso=errorSolicitado + 1
while (errorPaso>errorSolicitado):
    B[1] = A[1] - r*B[0]
    for i in np.arange(2,n-1):
        B[i] = A[i] - r*B[i-1] - s*B[i-2]
    dr=(A[n-1] - r*B[n-2] - s*B[n-3])/B[n-2]
    ds=(A[n] - s*B[n-2])/B[n-2]
    r+=dr
    s+=ds
    cont+=1;
    if(np.fabs(dr)>np.fabs(ds)):
        errorPaso=np.fabs(dr)
    else:
        errorPaso=np.fabs(ds)
    if(cont>=1000):
        print("El sistema no converge a las 1000 iteraciones")
        exit()
print(f" El valor de r={r:.4f} y el valor de s={s:.4f}")
if(r*r - 4*s>0):
    x1= (-r + (r*r-4*s)**0.5)/2.0
    x2= (-r - (r*r-4*s)**0.5)/2.0
    print(f"La solución es {x1:.4f} y {x2:.4f}")
else:
    real=-r/2.0;
    img =((-r*r + 4*s)**0.5)/2.0;
    print(f"La solución es ({real:.4f}{img:+.4f}i) y ({real:.4f}{-img:+.4f}i)")