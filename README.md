============================================================
PROYECTO 3 - TEORÍA DE LA COMPUTACIÓN
============================================================

[Link del funcionamiento](https://uvggt-my.sharepoint.com/:v:/g/personal/ram23601_uvg_edu_gt/IQARE4rJ_Fb3S78P4vqlcQ5FAe1xaeQQWhTmxwKBUa9ijvo?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=yzZBwt)

============================================================
DESCRIPCIÓN GENERAL
============================================================

Este proyecto implementa un SIMULADOR DE MÁQUINAS DE TURING 
de una sola cinta. El programa permite:

1. Leer una descripción formal de una MT desde un archivo YAML.
2. Simular paso a paso la ejecución sobre una o varias cadenas.
3. Mostrar las descripciones instantáneas (IDs) en consola.
4. Indicar si una cadena es ACEPTADA o RECHAZADA.

============================================================
ESTRUCTURA DEL PROYECTO
============================================================

Proyecto3/
├── main.py              -> Archivo principal que ejecuta las simulaciones
├── MT.py                -> Lógica de la Máquina de Turing
├── prueba_reco.yaml     -> Máquina que reconoce el lenguaje { aⁿbⁿ | n ≥ 1 }
├── prueba_alter.yam     -> Máquina que altera la cadena (a↔b)
└── README.md            -> Este archivo


Selecciona la opción deseada y el simulador procesará las
cadenas definidas en el archivo YAML correspondiente.

============================================================
SALIDA ESPERADA
============================================================

Durante la ejecución, el programa muestra en consola las 
"descripciones instantáneas" paso a paso del movimiento de
la cabeza sobre la cinta.

Al finalizar cada simulación, imprime:

✅ "Cadena aceptada" si termina en un estado de aceptación.
❌ "Cadena rechazada" si no llega a un estado final válido.

============================================================
DETALLES DE LAS MÁQUINAS
============================================================

------------------------------------------------------------
1️⃣  MÁQUINA RECONOCEDORA
------------------------------------------------------------

Lenguaje reconocido:
  L = { aⁿbⁿ | n ≥ 1 }

Descripción:
  - Marca cada 'a' con 'X' y busca una 'b' correspondiente.
  - Marca esa 'b' con 'Y'.
  - Repite hasta que todas las letras estén emparejadas.
  - Acepta si todas las 'a' y 'b' están correctamente emparejadas.

Resultados esperados:
  - ab → ACEPTADA ✅
  - aabb → ACEPTADA ✅
  - aaabbb → ACEPTADA ✅
  - aab → RECHAZADA ❌
  - abb → RECHAZADA ❌

------------------------------------------------------------
2️⃣  MÁQUINA ALTERADORA
------------------------------------------------------------

Función:
  - Alterar la cadena intercambiando todas las 'a' por 'b' 
    y todas las 'b' por 'a'.

Ejemplo de funcionamiento:
  Entrada: aabb  →  Salida: bbaa
  Entrada: abba  →  Salida: baab
  Entrada: bbaa  →  Salida: aabb
  Entrada: abab  →  Salida: baba

Todas las cadenas terminan en el estado final qf y son aceptadas.

============================================================
ARQUITECTURA DEL PROGRAMA
============================================================

Archivo: MT.py
-----------------
Contiene la clase TuringMachine y la función load_mt_from_yaml.
La clase maneja:
- Lectura de configuraciones (estados, símbolos, transiciones)
- Simulación paso a paso sobre la cinta
- Impresión de IDs instantáneas
- Detección de aceptación o rechazo

Archivo: main.py
-----------------
- Permite elegir la máquina a simular 
- Carga el YAML correspondiente
- Ejecuta todas las cadenas listadas en "inputs"
- Muestra resultados y conteo final

