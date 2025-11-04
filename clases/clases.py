#clase de contacto
class contacto:
    def ini_contacto(self,
                     nombre, apellido,
                     celular, email):
        self.nombre = nombre
        self.apellido = apellido
        self.celular = celular
        self.email = email

    def mostrar_contacto(self):
        print(f"""contacto:
        Nombre:{self.nombre}
        Apellido: {self.apellido}
        Celular: {self.celular}
        Email: {self.email}
        """)
#CODIGO PRINCIPAL
print("Clases y Objetos en python")
contacto1 = contacto()
contacto1.ini_contacto("juan","luis","4545","waza@gmail.com")
contacto1.mostrar_contacto()