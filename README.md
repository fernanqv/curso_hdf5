# Curso HDF5

Repositorio de prácticas para trabajar con almacenamiento **HDF5** en Python y con el conjunto de datos **Chimera**.

## Instalación de dependencias

El proyecto gestiona las dependencias con [**pixi**](https://pixi.sh).

### Opción 1: En local con `pixi`

1. Clona el repositorio y entra en la carpeta:
   ```bash
   git clone https://github.com/fernanqv/curso_hdf5.git
   cd curso_hdf5
   ```


## Uso

Activa el entorno del curso antes de ejecutar los scripts:

```bash
pixi shell
```

Una vez dentro del entorno:

- **Ejecutar un script en Python:**
  ```bash
  python FirstStepsHDF5.py
  ```
  (o directamente sin activar la shell: `pixi run python FirstStepsHDF5.py`).


- **Trabajar con Chimera (`FirstStepsChimera.py`):**
  Asegúrate de haber descargado previamente `python_tools.zip` (descomprimido para disponer de `get_matrices.py`) y los ficheros `.pbz2` de Chimera en el directorio desde el que ejecutes el script (puedes usar `PROMPT_descarga_chimera.txt` como guía para crear el script de descarga):
  ```bash
  python FirstStepsChimera.py
  ```
