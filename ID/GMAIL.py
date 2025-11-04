#Generador de email
print("***Bienvenido al Generador de Email***")
nombre=input("Ingresar tu nombre ")
apellido=input("Ingresar tu apellido ")
com=(f"{nombre.lower()}.{apellido.lower()}@gmail.com")
print(f"""Tu Correo es: 
{com}""")