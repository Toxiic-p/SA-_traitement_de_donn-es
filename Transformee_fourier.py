import math, cmath, matplotlib.pyplot as plt
#Exercice 1
#Q1
def f(t):
    if -10 <= t <= 10:
        return math.sin(math.pi*t)
    return 0
T=[-10+0.01*i for i in range(2001)]
fT=[f(t) for t in T]
plt.plot(T, fT)
plt.xlabel('t')
plt.ylabel('f(t)')
plt.title('Fonction f(t)')
plt.grid(True)
plt.show()

def F(w):
    if w == 0:
        return 0
    S=0
    for t in T:
        S+=0.01*f(t)*cmath.exp(-1j*w*t)
    return abs(S)
W=[0+0.01*i for i in range(1501)]
F_W=[F(w) for w in W]
plt.plot(W, [abs(f) for f in F_W])
plt.xlabel('w')
plt.ylabel('|F(w)|')
plt.title('Magnitude de la transformée de Fourier')
plt.grid(True)
plt.show()
#La figure montre que la magnitude de la transformée de Fourier de f(t) est symétrique par rapport à l'axe des ordonnées et présente des pics aux fréquences correspondant aux composantes sinusoïdales de f(t).

#Q2
#g(t) et G(w)
def g(t):
    if t not in T:
        return 0
    return 2*math.cos(3*math.pi*t)

def G(w):
    if w == 0:
        return 0
    S = 0
    for t in T:
        S += 0.01 * g(t) * cmath.exp(-1j * w * t)
    return S

#h(t) et H(w)
def h(t):
    if t not in T:
        return 0
    return 1.5*math.sin(1.5*math.pi*t)+2

def H(w):
    if w == 0:
        return 0
    S = 0
    for t in T:
        S += 0.01 * h(t) * cmath.exp(-1j * w * t)
    return S

#i(t) et I(w)
def i(t):
    if t not in T:
        return 0
    return 3*math.cos(2*math.pi*t)-1.5*math.sin(4*math.pi*t)

def I(w):
    if w == 0:
        return 0
    S = 0
    for t in T:
        S += 0.01 * i(t) * cmath.exp(-1j * w * t)
    return S
#Nous pouvons conjecturer que les fonctions G, H et I sont les transformées de Fourier des fonctions g, h et i respectivement. En effet, les transformées de Fourier sont des intégrales qui permettent de représenter une fonction dans le domaine fréquentiel. Les fonctions g, h et i sont toutes des combinaisons de fonctions sinusoïdales, ce qui est cohérent avec le fait que leurs transformées de Fourier présentent des pics aux fréquences correspondantes.
#En transformant ainsi les fonctions f, g, h et i, nous pouvons analyser leur contenu fréquentiel et identifier les composantes sinusoïdales qui les composent. Cela est particulièrement utile dans le traitement du signal et l'analyse de données, où la transformée de Fourier est un outil fondamental pour comprendre la structure des signaux et des fonctions.

#Exercice 2
with open('Signal.txt', 'r') as file:
    signal = file.read()
S = [float(x) for x in signal.strip().strip('[]').split(',')]
échantillonnage = [-10 + 0.01 * i for i in range(len(S))]
def séparation_reel_imaginaire(f):
    return abs(sum(S[k] * cmath.exp(-2j*cmath.pi*f*T[k])for k in range(len(S))) *0.01)
frequences = [0.01 * j for j in range(600)]
spectre = [séparation_reel_imaginaire(f) for f in frequences]
plt.plot(frequences, spectre)
plt.xlabel('Fréquence en Hz')
plt.ylabel('Magnitude')
plt.title('Spectre du signal')
plt.grid(True)
plt.show()

#Exercice 3
def Mand(c):
    z = 0
    modules = [0]
    for n in range(99):
        z = z*z + c
        modules.append(abs(z))
    return max(modules) - min(modules) <= 10000
#c=3+2i
print(Mand(3+2j))#False
#c=-1+0.25i
print(Mand(-1+0.25j))#True
#Rectangle de Mandelbrot
def rectangle_Mand(c):
    z = 0
    modules = [0]
    for n in range(99):
        z = z*z + c
        if abs(z) > 10000:
            return False
    return True
nx, ny = 1250, 1000
X=[]
Y=[]
for i in range(nx):
    x = -2+2.5*i/(nx-1)
    for j in range(ny):
        y = -1+2*j/(ny-1)
        c = complex(x, y)
        if rectangle_Mand(c):
            X.append(x)
            Y.append(y)
plt.plot(X, Y,',k')
plt.axis('equal')
plt.show()
X = []
Y = []
for i in range(nx):
    x = -1.5 + 0.5 * i / (nx - 1)     # de -1,5 à -1   (largeur 0,5)
    for j in range(ny):
        y = -0.5 + 1 * j / (ny - 1)   # de -0,5 à 0,5  (hauteur 1)
        if rectangle_Mand(complex(x, y)):
            X.append(x)
            Y.append(y)
plt.plot(X, Y, ",k")
plt.show()