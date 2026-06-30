# Gestión de Datos de Países en Python

**TPI – Programación 1 | UTN – Tecnicatura Universitaria en Programación**

## Descripción

Aplicación de consola en Python que permite gestionar un dataset de países con operaciones para cargar, actualizar, búsqueda, filtrado, ordenamiento y estadísticas. Los datos se persisten en un archivo CSV.

## Requisitos

- Python 3.x (sin librerías externas)

## Cómo ejecutar

```bash
python TP_Integrador.py
```

El programa carga automáticamente el archivo `paises.csv` ubicado en la misma carpeta.

## Opciones del menú

| Opción | Función |
|--------|---------|
| 1 | Agregar un nuevo país |
| 2 | Actualizar población y/o superficie de un país |
| 3 | Buscar país por nombre (parcial o exacto) |
| 4 | Filtrar por continente |
| 5 | Filtrar por rango de población |
| 6 | Filtrar por rango de superficie |
| 7 | Ordenar por nombre, población o superficie (asc/desc) |
| 8 | Mostrar estadísticas generales |
| 9 | Mostrar todos los países |
| 0 | Salir |

## Ejemplos de uso

**Agregar un país:**
```
Seleccione una opción: 1
Nombre: Suiza
Población: 9007789
Superficie (km²): 41285
Continente: Europa
OK. País 'Suiza' agregado correctamente.
```

**Filtrar por continente:**
```
Seleccione una opción: 4
Continente: América
  NOMBRE                     POBLACIÓN   SUPERFICIE (km²) CONTINENTE
  ...
```

**Estadísticas:**
```
Seleccione una opción: 8
  POBLACIÓN
    Mayor población : China (1,411,750,000)
    Menor población : Samoa (218,764)
    Promedio        : 98,432,100
  ...
```

## Estructura del proyecto

```
tpi_paises/
├── TP_Integrador.py # Código fuente principal
├── paises.csv     # Dataset base con 47 países
└── README.md      # Este archivo
```

## Formato del CSV

```
nombre,poblacion,superficie,continente
Argentina,45376763,2780400,América
Japón,125800000,377975,Asia
```

## Integrante

- Silvia Marina Vargas

## Links

- Repositorio: https://github.com/SMarina-27/TPI-Gestion-de-datos-de-paises-Programacion-1.git
- Video demostrativo: https://drive.google.com/file/d/1R3fsCMzxnRuYW5hpoQG-Rj5q344ngghf/view?usp=sharing
- Documentación PDF: https://drive.google.com/file/d/10JrSMl-rA4AXfnEzlXLPFV69OHobthVT/view?usp=sharing
