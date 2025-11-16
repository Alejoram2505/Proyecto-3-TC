# Proyecto 3 - Teoría de la Computación

[🔗 Link del funcionamiento](https://uvggt-my.sharepoint.com/:v:/g/personal/ram23601_uvg_edu_gt/IQBBOR2mclbMSqe8UHIMZsOVAfhtjNDCPSWri3enLRuNOMs?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=xgqS0D)

---

## Descripción general

Este proyecto implementa un **simulador de Máquinas de Turing (MT)** de una sola cinta.  
El programa permite:

1. Leer una descripción formal de una MT desde un archivo YAML.  
2. Simular paso a paso la ejecución sobre una o varias cadenas.  
3. Mostrar las descripciones instantáneas (IDs) en consola.  
4. Indicar si una cadena es **ACEPTADA** o **RECHAZADA**.

---

## Estructura del proyecto


```plaintext
Proyecto3/
├── main.py            -> Archivo principal que ejecuta las simulaciones
├── MT.py              -> Lógica de la Máquina de Turing
├── prueba_reco.yaml   -> Máquina que reconoce el lenguaje { aⁿbⁿ | n ≥ 1 }
├── prueba_alter.yaml  -> Máquina que altera la cadena (a↔b)
└── README.md          -> Este archivo
```

El simulador procesa las cadenas definidas en el archivo YAML correspondiente.

---

## Salida esperada

Durante la ejecución, el programa muestra en consola las  
**descripciones instantáneas** paso a paso del movimiento de la cabeza sobre la cinta.

Al finalizar cada simulación, imprime:

- ✅ “Cadena aceptada” si termina en un estado de aceptación.  
- ❌ “Cadena rechazada” si no llega a un estado final válido.

---

## Detalles de las máquinas

### 1️⃣ Máquina Reconocedora

**Lenguaje reconocido:**  
L = { aⁿbⁿ | n ≥ 1 }

**Descripción:**
- Marca cada `a` con `X` y busca una `b` correspondiente.  
- Marca esa `b` con `Y`.  
- Repite hasta que todas las letras estén emparejadas.  
- Acepta si todas las `a` y `b` están correctamente emparejadas.

**Resultados esperados:**
| Entrada | Resultado |
|----------|------------|
| ab | ✅ ACEPTADA |
| aabb | ✅ ACEPTADA |
| aaabbb | ✅ ACEPTADA |
| aab | ❌ RECHAZADA |
| abb | ❌ RECHAZADA |

---

### 2️⃣ Máquina Alteradora

**Función:**
- Alterar la cadena intercambiando todas las `a` por `b`  
  y todas las `b` por `a`.

**Ejemplo de funcionamiento:**
| Entrada | Salida esperada | Resultado |
|----------|------------------|------------|
| aabb | bbaa | ✅ |
| abba | baab | ✅ |
| bbaa | aabb | ✅ |
| abab | baba | ✅ |

Todas las cadenas terminan en el estado final **qf** y son **aceptadas**.

---

## Arquitectura del programa

### MT.py
Contiene la clase `TuringMachine` y la función `load_mt_from_yaml`.  
La clase maneja:
- Lectura de configuraciones (estados, símbolos, transiciones).  
- Simulación paso a paso sobre la cinta.  
- Impresión de IDs instantáneas.  
- Detección de aceptación o rechazo.

### main.py
- Permite elegir la máquina a simular.  
- Carga el YAML correspondiente.  
- Ejecuta todas las cadenas listadas en `inputs`.  
- Muestra los resultados y el conteo final.

---

## Evaluación según guía

**Máquina reconocedora (7 puntos):**
- 2 cadenas aceptadas (2 pts)  
- 2 cadenas rechazadas (2 pts)  
- Dificultad del diseño (3 pts)

**Máquina alteradora (7 puntos):**
- Ejecución sobre 4 cadenas (4 pts)  
- Dificultad del diseño (3 pts)

**Arquitectura del programa (1 punto):**
- Explicación y diseño modular (`MT.py` + `main.py`)

---

## Conclusión

El proyecto cumple con los objetivos planteados:
- Se implementó un simulador de Máquina de Turing funcional.
- Se desarrollaron dos ejemplos: una reconocedora y otra alteradora.
- Se demostró el proceso de simulación paso a paso y la modularidad del código.

