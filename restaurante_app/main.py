
import sys
from pathlib import Path

# Ensure project root is on sys.path so package imports work when running this script directly
project_root = Path(__file__).resolve().parent
if str(project_root) not in sys.path:
	sys.path.insert(0, str(project_root))

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# Crear restaurante
restaurante = Restaurante("Sabor Ecuatoriano")

# Crear productos
producto1 = Producto("Encebollado", 3.50, "Plato Principal")
producto2 = Producto("Coca Cola", 1.25, "Bebida")
producto3 = Producto("Torta de Chocolate", 2.00, "Postre")

# Crear clientes
cliente1 = Cliente("Carlos Pereira", "0912345678")
cliente2 = Cliente("María López", "0923456789")

# Agregar productos al restaurante
restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)
restaurante.agregar_producto(producto3)

# Agregar clientes al restaurante
restaurante.agregar_cliente(cliente1)
restaurante.agregar_cliente(cliente2)

# Mostrar información
print(restaurante)

restaurante.mostrar_productos()
restaurante.mostrar_clientes()