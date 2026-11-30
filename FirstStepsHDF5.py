import h5py as h5
import numpy as np

# 1. Crear 24 campos horarios de temperatura (datos de ejemplo)
data = np.zeros((24, 180, 360), dtype="float32")

# 2. Crear un archivo HDF5 y escribir el dataset
with h5.File("example_temperature.h5", "w") as f:
    dset = f.create_dataset("temperature", data=data)

    # 3. Añadir algunos atributos básicos
    dset.attrs["units"] = "kelvin"