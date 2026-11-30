TecMaps

Sistema de navegación en consola para localizar edificios dentro del campus del Tecnológico de Monterrey y obtener instrucciones para llegar a ellos.

Objetivo

TecMaps busca facilitar la orientación dentro del campus mediante un sistema que permite consultar edificios, encontrar rutas entre ellos y guardar información útil para futuras consultas.

Funcionalidades

Búsqueda de rutas: permite seleccionar un edificio de origen y uno de destino para obtener instrucciones de recorrido.

Búsqueda por alias: reconoce diferentes nombres y formas de escribir el nombre de un edificio.

Rutas con paradas: permite agregar edificios intermedios antes de llegar al destino.

Favoritos: permite agregar, consultar y eliminar edificios favoritos.

Historial: guarda las rutas consultadas para poder revisarlas y repetirlas posteriormente.

Selección de edificios: permite elegir un edificio escribiendo su nombre o seleccionándolo desde favoritos.

Gestión de usuarios: identifica al usuario mediante su matrícula y mantiene sus favoritos e historial de manera independiente.

Estructura del proyecto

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
    └── [carpetas de usuarios creadas al ejecutar]

Descripción de los archivos

main.py: contiene el menú principal y las funciones de interacción con el usuario, lectura y escritura de archivos, favoritos e historial.

rutas.py: contiene las funciones encargadas de calcular rutas entre edificios y construir recorridos con paradas intermedias.

database/edificios.txt: almacena los nombres oficiales de los edificios.

database/conexiones.txt: contiene las conexiones entre edificios y las instrucciones de recorrido en ambos sentidos.

database/alias.txt: almacena los nombres alternativos asociados a cada edificio.

usuarios/: almacena las carpetas individuales de los usuarios, incluyendo sus archivos de favoritos e historial.

Tecnologías y conceptos utilizados

El proyecto fue desarrollado en Python y utiliza:

Variables, tipos de datos y operadores.

Condicionales (if, elif, else y match).

Ciclos for y while.

Funciones propias, parámetros y valores de retorno.

Listas y listas de listas.

Manipulación de cadenas de texto.

Comprensiones de listas y enumerate().

Lectura y escritura de archivos de texto.

Creación y administración de carpetas mediante el módulo os.

Importación y utilización de una biblioteca propia (rutas.py).

Requisitos

Python 3.10 o superior.

No requiere instalar bibliotecas externas.

Instrucciones de ejecución

Descargar o clonar el repositorio.

Abrir la carpeta del proyecto en Visual Studio Code o en una terminal.

Verificar que se encuentren los archivos y carpetas necesarios.

Ejecutar el programa desde la carpeta principal:

python main.py

Ingresar la matrícula cuando el programa lo solicite.

Utilizar las opciones del menú para consultar edificios, buscar rutas, administrar favoritos y revisar el historial.

Almacenamiento de información

Los datos generales de los edificios se encuentran en la carpeta database/.

La información personal de cada usuario se almacena en archivos de texto independientes dentro de su carpeta correspondiente:

favoritos.txt: contiene los edificios guardados como favoritos.

historial.txt: contiene las rutas consultadas, incluyendo las paradas intermedias.

La información se conserva entre ejecuciones del programa.
