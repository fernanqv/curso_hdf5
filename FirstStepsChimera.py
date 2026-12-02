# Carga el entorno curso_hdf5 antes de ejecutar este script: 
# pixi shell

import get_matrices

# No olvides que, tal y como lo han programado, al poner el PATH es necesario añadir el caracter / al final.
matrices4=get_matrices.get_matrices("./", 4)
matrices4_T4=get_matrices.get_matrices("./",subtrees=['submats_4_T4.pbz2'])

print(len(matrices4))
print(matrices4[0].matrix)

print(len(matrices4_T4))
print(matrices4_T4[0].matrix)


