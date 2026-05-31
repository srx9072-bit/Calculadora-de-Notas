# Calculadora de Notas Estudiantiles

Sistema de consola en Python para registrar estudiantes, calcular notas finales (zona + examen) y generar reportes de rendimiento académico.

## Características

- Registrar estudiantes con nombre y carné
- Ingresar nota de zona (0–60) y examen (0–40)
- Calcular nota final automáticamente
- Clasificación: Excelente / Muy Bueno / Bueno / Suficiente / Reprobado
- Reporte general con promedio, aprobados, reprobados y distribución por rango
- Búsqueda por nombre o carné
- Eliminar estudiantes con confirmación
- Modo demo con datos de prueba

## Cómo ejecutar

```bash
# Modo demo (sin necesidad de ingresar datos)
python calculadora.py

# Modo interactivo con menú completo
python calculadora.py --menu
```

No requiere librerías externas. Solo Python 3.

## Escala de notas

| Rango | Clasificación |
|-------|--------------|
| 90–100 | Excelente |
| 80–89 | Muy Bueno |
| 70–79 | Bueno |
| 60–69 | Suficiente |
| 0–59 | Reprobado |

> Zona máxima: 60 pts | Examen máximo: 40 pts | Mínimo aprobatorio: 60 pts

## Tecnologías

- Python 3

## Autor

Sergio Francisco Reyes Xitumul
