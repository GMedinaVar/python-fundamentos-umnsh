#Crea un «ticket de compra» con f-strings: producto, cantidad, precio unitario, subtotal, IVA (16 %) y total, con dos decimales y los montos alineados a la derecha.

producto = "Cuaderno"
precio = 45.5
cantidad = 3
subtotal = precio * cantidad
IVA = subtotal / 100 * 16
total = subtotal + IVA
print(f"producto: {producto:>12}\ncantidad: {cantidad:>12}\nsubtotal: {subtotal:>12}\nIVA: {IVA:>17}\nTotal: {total:>15.2f}")
