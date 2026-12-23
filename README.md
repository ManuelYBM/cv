# CV de Manuel Yahir Basto Martin

Este directorio contiene las dos versiones del currículum:

- `cv_es.tex`: versión en español.
- `cv_en.tex`: versión en inglés.

## Compilación

En Windows se necesita una distribución de LaTeX. La opción recomendada para
este proyecto es [MiKTeX](https://miktex.org/download). Después de instalarla,
cierra y vuelve a abrir PowerShell para que reconozca los comandos.

Desde esta carpeta, ejecuta:

```powershell
pdflatex cv_es.tex
pdflatex cv_en.tex
```

Para abrir los PDF generados:

```powershell
start cv_es.pdf
start cv_en.pdf
```

Con `latexmk` instalado:

```powershell
latexmk -pdf cv_es.tex
latexmk -pdf cv_en.tex
```

Los PDF generados se llamarán `cv_es.pdf` y `cv_en.pdf`.

## CV adaptados por vacante

La carpeta `applications/` contiene el tablero de vacantes verificadas, los
textos de postulación y una versión de una página para cada puesto. Consulta
primero `applications/README.md`, porque también registra vacantes cerradas o
incompatibles con la fecha de graduación.

Para regenerar y compilar todas las versiones adaptadas:

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\compile_tailored.ps1
```

Las frases variables se administran en `tools/build_tailored_cvs.py`; los `.tex`
de `applications/` se generan automáticamente.

## Fecha de graduación

Ambas versiones indican mayo de 2027 como fecha de graduación.
