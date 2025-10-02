#!/usr/bin/env python3

import sympy as sp
from sympy import symbols, diff, integrate, solve, simplify, expand, factor, limit, series

def main():
    print("=" * 60)
    print("PROJET SYMPY - CALCUL SYMBOLIQUE")
    print("=" * 60)
    
    # Déclaration des variables symboliques
    x, y, z = symbols('x y z')
    a, b, c = symbols('a b c')
    
    print("\n1. 🎯 VARIABLES SYMBOLIQUES")
    print("   Variables créées : x, y, z, a, b, c")
    
    print("\n2. 📈 CALCUL DE DÉRIVÉES")
    print("-" * 40)
    
    # Exemple 1 : Dérivée simple
    expr1 = x**2 + 3*x + 2
    deriv1 = diff(expr1, x)
    print(f"   f(x) = {expr1}")
    print(f"   f'(x) = {deriv1}")
    
    # Exemple 2 : Dérivée trigonométrique
    expr2 = sp.sin(x) * sp.cos(x)
    deriv2 = diff(expr2, x)
    print(f"   f(x) = {expr2}")
    print(f"   f'(x) = {deriv2}")
    
    print("\n3. 📊 CALCUL D'INTÉGRALES")
    print("-" * 40)
    
    # Exemple 1 : Intégrale indéfinie
    integral1 = integrate(x**2, x)
    print(f"   ∫ x² dx = {integral1}")
    
    # Exemple 2 : Intégrale définie
    integral2 = integrate(sp.sin(x), (x, 0, sp.pi))
    print(f"   ∫ sin(x) dx de 0 à π = {integral2}")
    
    print("\n4. 🎓 RÉSOLUTION D'ÉQUATIONS")
    print("-" * 40)
    
    # Exemple 1 : Équation polynomiale
    solutions1 = solve(x**2 - 4, x)
    print(f"   Solutions de x² - 4 = 0 : {solutions1}")
    
    # Exemple 2 : Système d'équations
    eq1 = 2*x + 3*y - 6
    eq2 = x - y - 1
    solutions2 = solve([eq1, eq2], [x, y])
    print(f"   Système : 2x + 3y = 6, x - y = 1")
    print(f"   Solution : {solutions2}")
    
    print("\n5. 🔧 SIMPLIFICATION D'EXPRESSIONS")
    print("-" * 40)
    
    # Exemple 1 : Simplification
    expr_complex = (x + 1)**2 - (x - 1)**2
    simple_expr = simplify(expr_complex)
    print(f"   Expression : {expr_complex}")
    print(f"   Simplifiée : {simple_expr}")
    
    # Exemple 2 : Développement
    expr_dev = expand((x + y)**3)
    print(f"   (x + y)³ développé : {expr_dev}")
    
    print("\n6. 📚 LIMITES ET SÉRIES")
    print("-" * 40)
    
    # Exemple 1 : Limite
    lim = limit(sp.sin(x)/x, x, 0)
    print(f"   lim(x→0) sin(x)/x = {lim}")
    
    # Exemple 2 : Série de Taylor
    taylor_series = series(sp.cos(x), x, 0, 6)
    print(f"   Série de cos(x) : {taylor_series}")
    
    print("\n" + "=" * 60)
    print("✅ PROJET TERMINÉ AVEC SUCCÈS!")
    print("=" * 60)

if __name__ == "__main__":
    main()