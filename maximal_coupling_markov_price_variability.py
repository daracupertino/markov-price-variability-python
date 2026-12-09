# -*- coding: utf-8 -*-
"""
Created on Tue Dec  8 16:08:29 2026

@author: Dara Cupertino
"""

# -*- coding: utf-8 -*-
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# ======================================================
# 1. Leitura dos dados e cálculo das variações percentuais

L = pd.read_csv('preco_leite_2013_2025.csv', header=None).to_numpy()

le = np.size(L)
A = L.T.flatten()

V = (A[1:le] - A[:le-1]) / A[:le-1]

# Primeira variação: janeiro de 2013 em relação a dezembro de 2012.
V = np.insert(V, 0, (A[0] - 0.98)/0.98)

V = 100*np.reshape(V, (np.shape(L.T))).T

# ======================================================
# 2. Discretização dos estados e matriz de frequências

bins = np.array([-np.inf, -4, -2, 0, 2, 4, 6, np.inf])

m = len(bins) - 1
n = V.shape[1]

F = np.zeros((m, n))

for k in np.arange(V.shape[1]):
    hist, _ = np.histogram(V[:,k], bins)
    F[:,k] = 100*hist/V.shape[0]

# ======================================================
# 3. Construção dos fluxos e obtenção da matriz de transição

G = np.zeros((m,n-1))
Gp = np.zeros((m,n-1))
H = np.zeros((m,n-1))

for k in np.arange(n-1):
    G[:,k] = F[:,k+1]-F[:,k]
    i = np.where(G[:,k]>0)
    if np.sum(G[i,k]) > 0:
        H[i,k] = G[i,k]/np.sum(G[i,k])
    Gp[np.where(G[:,k]<0),k] = abs(G[np.where(G[:,k]<0),k])

T = np.zeros((m,m))

for j in np.arange(n-1):
    for k in np.arange(m):
        T[k,k] = T[k,k] + F[k,j] - Gp[k,j]
        T[:,k] = T[:,k]+ Gp[:,j]*H[k,j]

somas = np.sum(T, axis=1, keepdims=True)

if np.any(somas <= 0):
    raise ValueError("Existem estados sem fluxos de origem.")

P = T / somas

assert np.all(P >= 0)
assert np.all(P <= 1)
assert np.allclose(P.sum(axis=1), 1)

# ======================================================
# 4. Simulação e visualização dos resultados

mu = [F[:,0]/100]
distr_hist = mu
n_iteracoes = 12

for x in range(n_iteracoes):
    mu = np.matmul(mu, P)
    print(mu)
    distr_hist = np.append(distr_hist, mu, axis=0)

    df_distr_hist = pd.DataFrame(distr_hist, columns=[
        '$s_1$', '$s_2$', '$s_3$', '$s_4$',
        '$s_5$', '$s_6$', '$s_7$'])

    df_distr_hist.plot(
        legend=True,
        xlim=(0, n_iteracoes),
        xlabel='Passos da Cadeia',
        ylabel='Probabilidade'
    )

    plt.legend(loc='center left', bbox_to_anchor=(1, 0.5))
    plt.tight_layout()

plt.show()