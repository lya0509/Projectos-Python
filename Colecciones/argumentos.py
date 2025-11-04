print("argumentos de variables")
#arg = argumentos - tupla
#**kwargs - keyword argumends - diccioanrio
def super(nombre, *args, **kwargs):
    print(f"superheroe: {nombre} - {args}. Más info: {kwargs}")
    #for superpoder in args:
        #print(f"superheroe: {superpoder}")
#llamamos a la funcion
super("spiderman", "telaraña", "fuerza", edad=17, empresa="marvel")
super("iroman", "armadura", "inteligencia","playboy", "filantropo")

#opcional enviar mas info
super("mi vecino :V")