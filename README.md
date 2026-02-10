A01703274_A5.2
Actividad 5.2 – Ejercicio de Programación 2

Materia: Pruebas de Software y Aseguramiento de la Calidad
Lenguaje: Python
Alumno: Alejandro M. Morales Bricio

### Descripción general

En esta actividad se desarrolló un programa en Python cuyo objetivo es calcular el costo total de ventas a partir de archivos en formato JSON.
El sistema recibe un catálogo de productos con precios y un registro de ventas, procesa la información, maneja datos inválidos y genera resultados claros y legibles para el usuario.

El programa cumple con los estándares de codificación PEP 8, incorpora manejo de errores y fue validado mediante herramientas de análisis estático.

### Estructura del proyecto

A01703274_A5.2/
├── P2/
│ ├── source/
│ │ └── compute_sales.py
│ │
│ ├── tests/
│ │ ├── TC1.ProductList.json
│ │ ├── TC1.Sales.json
│ │ ├── TC2.Sales.json
│ │ └── TC3.Sales.json
│ │
│ └── results/
│ ├── SalesResults.txt
│ ├── SalesResults_TC1.txt
│ ├── SalesResults_TC2.txt
│ ├── SalesResults_TC3.txt
│ ├── TC1_output.txt
│ ├── TC2_output.txt
│ ├── TC3_output.txt
│ ├── flake8_report.txt
│ └── pylint_report.txt
│
├── .flake8
└── README.md

### Ejecución del programa

El programa se ejecuta desde la línea de comandos con el siguiente formato:

python compute_sales.py priceCatalogue.json salesRecord.json

Ejemplo de ejecución para los casos de prueba:

python P2/source/compute_sales.py P2/tests/TC1.ProductList.json P2/tests/TC1.Sales.json

### Resultados generados

Cada ejecución produce:

Salida en consola, redireccionada a un archivo .txt

Archivo SalesResults.txt con:

Número de ítems procesados

Número de ítems omitidos

Costo total de ventas

Tiempo de ejecución

Los resultados específicos de cada caso de prueba se almacenan en:

SalesResults_TC1.txt

SalesResults_TC2.txt

SalesResults_TC3.txt

Toda la evidencia se encuentra en la carpeta results.

### Manejo de errores

El programa incluye mecanismos para:

Detectar productos inválidos o inexistentes

Mostrar advertencias en consola

Continuar la ejecución sin interrupciones

Registrar correctamente los ítems omitidos

Esto garantiza robustez ante datos incorrectos.

### Casos de prueba ejecutados

Se ejecutaron correctamente los siguientes casos de prueba:

TC1.Sales.json

TC2.Sales.json

TC3.Sales.json

Todos los casos producen resultados válidos y verificables.

### Análisis estático y calidad del código

Se utilizaron herramientas de análisis estático para validar la calidad del código:

Flake8

Resultado: Cero errores

Reporte almacenado en: results/flake8_report.txt

Pylint

Resultado: Sin errores críticos

Reporte almacenado en: results/pylint_report.txt

El código cumple con el estándar PEP 8.

### Evidencia de entrega

La evidencia solicitada para la actividad incluye:

Archivos de salida de ejecución

Resultados por caso de prueba

Reportes de análisis estático

Código fuente completo en el repositorio Git

No se incluyen capturas de pantalla, ya que toda la evidencia es reproducible y verificable mediante archivos de texto.

### Conclusión

El programa cumple con todos los requisitos establecidos en la Actividad 5.2:

Correcta ejecución de los casos de prueba

Manejo adecuado de errores

Cumplimiento del estándar PEP 8

Análisis estático sin errores

Evidencia completa y organizada