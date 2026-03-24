import numpy as np
a=float(input('Insira o valor do menor lado da laje em metros (lado a): '))
b=float(input('Insira o valor do maior lado da laje em metros (lado b): '))
h=float(input('Insira o valor da espessura da laje em metros: '))
x=a/2
y=b/2
p=float(input('Insira o valor da carga P em kN/m²: '))
e=float(input('Insira o valor do módulo de elasticidade: '))
v=float(input('Insira o valor do coeficiente de poisson: '))
# rigidez da placa
D=(e*(h**3))/(12*(1-(v**2)))

# número de termos da série
N = 15

# inicialização
w = 0
Mx = 0
My = 0
Mxy = 0

# série de Navier (somente ímpares)
for m in range(1, N+1, 2):
    for n in range(1, N+1, 2):

        termo = ((m/a)**2 + (n/b)**2)

        seno = np.sin(m * np.pi * x / a) * np.sin(n * np.pi * y / b)
        cosseno = np.cos(m * np.pi * x / a) * np.cos(n * np.pi * y / b)

        # ======================
        # FLECHA
        # ======================
        w += (16 * p) / (D * np.pi**6) * (
            seno / (m * n * termo**2)
        )

        # ======================
        # MOMENTO Mx
        # ======================
        Mx += (16 * p) / (np.pi**4) * (
            ((m/a)**2 + v * (n/b)**2) /
            (m * n * termo**2)
        ) * seno

        # ======================
        # MOMENTO My
        # ======================
        My += (16 * p) / (np.pi**4) * (
            (v * (m/a)**2 + (n/b)**2) /
            (m * n * termo**2)
        ) * seno

        # ======================
        # MOMENTO Mxy
        # ======================
        Mxy += -(16 * (1 - v) * p) / (np.pi**4 * a * b) * (
            cosseno / (termo**2)
        )

# ======================
# RESULTADOS
# ======================
print('\nRESULTADOS NO CENTRO DA LAJE:\n')
print(f'Flecha (w) = {w:.6e} m')
print(f'Mx = {Mx:.2f} kN.m/m')
print(f'My = {My:.2f} kN.m/m')
print(f'Mxy = {Mxy:.2f} kN.m/m')