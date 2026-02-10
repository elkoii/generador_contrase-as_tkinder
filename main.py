from tkinter import *
from tkinter import messagebox
from random import choice,randint,shuffle
import pyperclip


# ----------------------------  GENERAR PASWWORD NUEVO------------------------------- #

def generar_password():

    letras = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numeros = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    simbolos = ['!', '#', '$', '%', '&', '(', ')', '*', '+']


    password_letras= [choice(letras) for _ in range(randint(8,10))] #choice para elegir al azar de esa lista y rango de cuantos caracteres
    password_simbolos= [choice(simbolos) for _ in range(randint(2,4))]
    password_numeros= [choice(numeros) for _ in range(randint(2,4))]

    password_list= password_letras + password_simbolos + password_numeros # nueva lista con todos los valores d letras numeros y simbolos
    shuffle(password_list) #La funcion shuffle nos permite mezclar todos los valores


    password = "".join(password_list) #la funcion join nos permite unir cadenas texto en este caso las letras simbolos y numeros sin espacios
    ingresar_password.insert(0,password)
    pyperclip.copy(password)  #La libreria pyperclip nos permite copiar cosas automaticamente


# ---------------------------- GUARDAR DATOS ------------------------------- #

def guardar():   #Crear la funcion que creara o añadira elementos ingresados usando nuestro boton

    #usamos get para obtener lo ingresado por el usuario en otra variable nueva
    sitioweb=ingresar_sitio_web.get()
    username=ingresar_username.get()
    password=ingresar_password.get()

    if len(sitioweb) ==0 or len(password) ==0:

        messagebox.showinfo(title="Oops", message="Por favor asegurese de no dejar ningun campo vacio")
    else:

        # Mesagge box para ventanas emergentes ya sea de confirmacion o alerta o error
        # se guarda la confirmacion de la ventana en una variable y dsps se valida.
        is_ok =messagebox.askokcancel(title=sitioweb, message=f"Estos son los datos ingresados: \n Email:{username}\n "
                                                              f"Password:{password}\n ¿Quieres Guardarlos?")

        if is_ok:
            with open("data.txt", mode="a") as  nuevo_archivo:#si se usa W o A cuando aun no esta creado el archivo lo crea de 0
                nuevo_archivo.write(f"{sitioweb} l {username} l {password}\n")
                ingresar_sitio_web.delete(0,END) #La funcion delete borra los datos anteriores de la barra de escribir una vez q guarda los escritos
                ingresar_password.delete(0,END)




# ---------------------------- CONFIGURACION DE VENTANA E IMAGEN ------------------------------- #

#Creamos la ventana
window=Tk()
window.title("Generador de Contraseñas")
window.config(padx=50,pady=50) #Para dar un margen interno o separacion de 20



lienzo=Canvas(width=200,height=200,) #Creamos el lienzo con las medidas deseadas
imagen_fondo=PhotoImage(file="logo.png") #Creamos la variable con la imagen
lienzo.create_image(100,100,image=imagen_fondo) #y ponemos config deseada en este caso empezar en 100 y 100 para que este centrada
lienzo.grid(row=0,column=1)

# Etiquetas
label_sitio_web = Label(text="Sitio Web:")
label_sitio_web.grid(row=1, column=0)

label_username = Label(text="Email/Username:")
label_username.grid(row=2, column=0)

label_password = Label(text="Password:")
label_password.grid(row=3, column=0)

# Campos de entrada (Entry)
ingresar_sitio_web = Entry(width=35)
ingresar_sitio_web.grid(row=1, column=1, columnspan=2)
ingresar_sitio_web.focus()

ingresar_username = Entry(width=35)
ingresar_username.grid(row=2, column=1, columnspan=2)
ingresar_username.insert(0, "sanchezvelazquez.eduardo@gmail.com")

ingresar_password = Entry(width=21)
ingresar_password.grid(row=3, column=1)

# Botones
boton_generar = Button(text="Generar Password", command=generar_password)
boton_generar.grid(row=3, column=2)

boton_add = Button(text="Añadir", width=36, command=guardar)
boton_add.grid(row=4, column=1, columnspan=2)








window.mainloop()