# Sistema de nómina en Python

Proyecto de la Actividad Integradora de Programación I. El programa solicita los datos de un empleado, valida su cédula ecuatoriana, calcula ingresos y descuentos, y genera un recibo mensual con el sueldo neto.

**Autor:** Tomás Romero  
**Repositorio:** `nomina-python-romero`

## Funciones principales

- Validación de longitud, provincia, tercer dígito y dígito verificador de la cédula.
- Cálculo del valor por hora y del pago de horas extra.
- Cálculo del aporte personal al IESS del 9,45 %.
- Validación de sueldo, horas extra, bono y anticipos.
- Manejo de entradas incorrectas mediante `try/except ValueError`.
- Recibo ordenado con valores monetarios de dos decimales.
- Clasificación del sueldo neto en rango bajo, medio o alto.

## Ejecución

### Windows

```text
py nomina.py
```

### macOS y Linux

```text
python3 nomina.py
```

## Pruebas automáticas

### Windows

```text
py -m unittest -v
```

### macOS y Linux

```text
python3 -m unittest -v
```

## Generación del ejecutable

### Windows

```text
py -m pip install pyinstaller
py -m PyInstaller --onefile nomina.py
```

El ejecutable se genera dentro de la carpeta `dist`. Las carpetas `build` y `dist` no se incluyen en el repositorio.

## Captura del recibo

![Recibo final del sistema de nómina](evidencias/recibo-final.png)

La carpeta `evidencias` también contiene capturas de las validaciones, las pruebas automáticas y el ejecutable de Windows en funcionamiento.

## Mejoras de colaboradores

Esta tabla se completará únicamente después de que cada colaborador realice su mejora desde su propia cuenta de GitHub.

| Colaborador | Usuario de GitHub | Mejora realizada | Commit |
|---|---|---|---|
| Pendiente | Pendiente | Pendiente | Pendiente |
| Pendiente | Pendiente | Pendiente | Pendiente |
| Pendiente | Pendiente | Pendiente | Pendiente |

## Estructura del proyecto

```text
nomina-python-romero/
|-- nomina.py
|-- test_nomina.py
|-- README.md
|-- .gitignore
`-- evidencias/
```
