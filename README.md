🔐 Generador de Contraseñas con Python (Tkinter)
## 🖼️ Vista previa

![Vista previa de la aplicación](images/preview.png)


Aplicación de escritorio desarrollada en Python que permite generar contraseñas seguras de forma aleatoria, copiarlas automáticamente al portapapeles y guardarlas junto con el sitio web y usuario en un archivo local.

Este proyecto fue creado como práctica de programación en Python, interfaces gráficas (GUI), manejo de archivos y lógica de generación segura de contraseñas.

📌 Descripción

El generador crea contraseñas combinando:

Letras mayúsculas y minúsculas

Números

Símbolos especiales

La aplicación incluye una interfaz gráfica construida con Tkinter, validaciones básicas de datos y confirmación antes de guardar la información.

✨ Funcionalidades

✅ Generación aleatoria de contraseñas seguras

✅ Mezcla automática de caracteres (shuffle)

✅ Copia automática de la contraseña al portapapeles

✅ Interfaz gráfica simple e intuitiva

✅ Validación de campos obligatorios

✅ Confirmación antes de guardar datos

✅ Almacenamiento local en archivo data.txt

🛠️ Tecnologías utilizadas

Python

Tkinter (GUI)

Random (choice, randint, shuffle)

Pyperclip

Manejo de archivos (open, write)

📂 Estructura del proyecto
password-generator/
│
├── main.py
├── logo.png
├── data.txt
└── README.md

▶️ Cómo ejecutar el proyecto
1️⃣ Clonar el repositorio
git clone https://github.com/elkoii/generador_contrase-as_tkinder.git
cd generador_contrase-as_tkinder

2️⃣ (Opcional) Crear entorno virtual
python -m venv .venv


Activar entorno virtual (Windows):

.\.venv\Scripts\Activate.ps1

3️⃣ Instalar dependencias
pip install pyperclip


(Tkinter viene incluido con Python)

4️⃣ Ejecutar la aplicación
python main.py


Se abrirá una ventana con la interfaz gráfica del generador de contraseñas.

🧠 ¿Cómo funciona internamente?
🔹 Generación de contraseña

Se generan listas aleatorias de:

letras (8–10)

símbolos (2–4)

números (2–4)

Se combinan todas las listas

Se mezclan usando shuffle

Se convierten en string con join

🔹 Portapapeles

La contraseña generada se copia automáticamente usando pyperclip.copy()

🔹 Guardado de datos

Los datos se validan antes de guardarse

Se pide confirmación al usuario

Se almacenan en el archivo data.txt

Formato del archivo:

sitio_web | email | password

⚠️ Notas importantes

El archivo data.txt se crea automáticamente si no existe

La información se guarda en texto plano (proyecto educativo)

No está pensado para uso en producción

🚀 Posibles mejoras futuras

Encriptar contraseñas antes de guardarlas

Permitir elegir longitud y tipo de caracteres

Búsqueda de contraseñas guardadas

Exportar a CSV o JSON

Versión ejecutable (.exe)

👨‍💻 Autor

Proyecto creado por Koi como parte de su aprendizaje en Python, interfaces gráficas y desarrollo de aplicaciones de escritorio.