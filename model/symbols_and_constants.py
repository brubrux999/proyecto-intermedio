import sympy as sp

# Símbolos globales
x, p = sp.symbols("x p", real=True)

# Símbolos de la partícula
L = sp.Symbol("L", positive=True)
m = sp.Symbol("m", positive=True)
hbar = sp.Symbol(r"hbar", positive=True)
E = sp.Symbol("E", positive=True) # de momento la +unica sol no trivial

# Constantes de integración
C1 = sp.Symbol("C1", real=True, nonzero=True)
C2 = sp.Symbol("C2", real=True)

# Parámetros físicos y de energía unitarios
unit_physical_parameters = {C1:1, L:1}
unit_energy_parameters = {sp.pi:1, hbar:1, L:1, m:1}

# Paletas de colores para la graficadora
colors = {
    "quantum": ["#7961A8", "#5686B5", "#59A68D", "#D58C91"],
    "pastel": ["#AFC4D5", "#B8D5C8", "#D9BBD3", "#E9D6AA"],
    "océano": ["#173F5F", "#206A83", "#328A9E", "#65B6AC", "#A8D5C2"],
    "tierra": ["#173F5F", "#206A83", "#328A9E", "#65B6AC", "#A8D5C2"],
    "lavanda": ["#E5D9F2", "#CBB7E8", "#A98BD2", "#8064AD"],
    "nórdico": ["#8296A5", "#B7B9A8", "#D4AFA0"],
    "atardecer": ["#F6D365", "#F3A65A", "#E97959", "#D65D73", "#A95783", "#704F83"],
    "vintage": ["#788AA3", "#9CAFC0", "#A8B59A", "#D0B58C", "#C68F7A", "#B77C87", "#897A9C"]
}