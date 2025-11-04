#formato de cadenas :D
var_hola="Hola"
var_mundo="Mundo"
print(var_hola + var_mundo)
print(var_hola + " " + var_mundo)

#interpolacion de cadenas
var_hola_mundo = f"mi cadena: {var_hola} {var_mundo}"
print(var_hola_mundo)

#multilineas
print(f"""mi cadena:
{var_hola} 
{var_mundo}""")