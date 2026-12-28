# Exercise 4-13: Buffet
# A buffet-style restaurant offers only five basic foods. Think of five simple
# foods and store them in a tuple.
# - Use a for loop to print each food the restaurant offers.
# - Try to modify one of the items and make sure that Python rejects the
#   change.
# - The restaurant changes its menu, replacing two of the items with different
#   foods. Add a line that rewrites the tuple and then use a for loop to print
#   each of the items on the revised menu.

print("Lista original del menú de comidas:")
foods = ('carne asada', 'pollo asado', 'arroz blanco', 'sopa de verduras', 'pan')
for food in foods:
    print(food)

# Intentar cambiar el valor del elemento ubicado en el indice 0 de la tupla.
# foods[0] = 'filete de cerdo' # Puedes quitar el '#' para probar el error.

print("\nLista cambiada del menú de comidas:")
foods = ('carne asada', 'fajas de carne', 'arroz blanco', 'sopa de verduras', 'filete de cerdo')
for food in foods:
    print(food)
