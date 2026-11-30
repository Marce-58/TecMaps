🏫 TecMaps

Sistema de navegación dentro del campus

TecMaps es una aplicación desarrollada en Python que permite a los estudiantes encontrar rutas entre los diferentes edificios del campus del Tecnológico de Monterrey mediante una interfaz de consola.

El proyecto busca facilitar la orientación dentro del campus, ofreciendo herramientas para consultar edificios, planificar recorridos y guardar rutas frecuentes.

✨ Funcionalidades

Funcionalidad

Descripción

🧭 Buscar rutas

Obtén instrucciones para llegar de un edificio a otro.

📍 Paradas intermedias

Agrega edificios al recorrido antes de llegar al destino.

🔎 Búsqueda por alias

Encuentra edificios utilizando nombres alternativos.

⭐ Favoritos

Guarda, consulta y elimina tus edificios favoritos.

📖 Historial

Consulta y repite rutas realizadas anteriormente.

👤 Usuarios

Mantén favoritos e historial independientes para cada usuario.

🗂️ Estructura del proyecto

TecMaps/
│
├── main.py
├── rutas.py
├── README.md
│
├── database/
│   ├── edificios.txt
│   ├── conexiones.txt
│   └── alias.txt
│
└── usuarios/
    └── [usuario]/
        ├── favoritos.txt
        └── historial.txt

📁 Archivos principales

main.py: contiene el menú principal, la interacción con el usuario y la administración de favoritos e historial.

rutas.py: contiene las funciones encargadas de calcular rutas y construir recorridos con paradas intermedias.

edificios.txt: almacena los edificios disponibles.

conexiones.txt: contiene las conexiones e instrucciones de recorrido.

alias.txt: almacena los nombres alternativos de los edificios.

usuarios/: almacena los datos individuales de cada usuario.

⚙️ Tecnologías utilizadas

El proyecto utiliza Python y conceptos fundamentales de programación:

Funciones y modularización.

Condicionales y estructuras de selección.

Ciclos for y while.

Listas y listas de listas.

Manipulación de cadenas.

Comprensiones de listas y enumerate().

Lectura y escritura de archivos.

Manejo de directorios mediante os.

Biblioteca propia para la gestión de rutas.

🚀 Instalación y ejecución

Requisitos:

Python 3.10 o superior.

Visual Studio Code o cualquier editor compatible con Python.

Pasos:

Clona el repositorio:

git clone https://github.com/Marce-58/TecMaps.git

Accede a la carpeta:

cd TecMaps

Ejecuta el programa:

python main.py

Ingresa tu matrícula y comienza a utilizar TecMaps.

No es necesario instalar bibliotecas externas.

💾 Almacenamiento de datos

TecMaps utiliza archivos de texto para conservar la información.

Los archivos de database/ contienen la información general del campus.

Cada usuario cuenta con su propia carpeta dentro de usuarios/.

Los favoritos y el historial se conservan entre ejecuciones.