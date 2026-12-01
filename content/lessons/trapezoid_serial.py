import numpy as np

def trapezoid_rule(f,N,a,b):
    dx = (b-a)/N
    s = 0.5*f(a) + 0.5*f(b)
    i = np.arange(a+dx,b,dx)
    s += np.sum(list(map(f,i)))
    return dx * s
