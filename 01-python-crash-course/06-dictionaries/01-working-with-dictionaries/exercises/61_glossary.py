# Exercise 6-3: Glossary
# You can use a Python dictionary to model a real dictionary. However, to
# avoid confusion, we will call it a "glossary".
# - Think of five programming words you have learned in previous chapters
#   and use them as keys in your glossary. Store their meanings as values.
# - Print each word and its meaning in a cleanly formatted output. You could
#   print the word followed by a colon and then the definition, or the word
#   on one line and the indented definition on a second line. Use the
#   newline character (\n) to insert a blank line between each
#   word-definition pair in the output.

glossary = {
    'variable': 'Es un espacio en memoria que nos permite almacenar tipos de valores, es como una etiqueta'
    ' a la que le podemos asignar valores. Una variable hace referencia a un valor.', 
    'lista': 'Una lista es una colección de elementos ordenados de manera particular.',
    'tupla': 'Una tupla es una lista inmutable, es decir es una coleccion de elementos inmutables, esto lo hace una'
    ' estructura de datos simple a comparacion de una lista.',
    'prueba condicional': 'Es una expresion que puede evaluarse como verdadera (True), o falsa (False).',
    'diccionario': 'Es una coleccion de pares clave-valor, en la que cada valor esta asociado/conectado a una clave,'
    ' permitiendonos acceder a valores mediante claves.'
    }

print("Significados de algunos conceptos de programación")

print("\nVariable:")
print(glossary['variable'])

print("\nLista:")
print(glossary['lista'])

print("\nTupla:")
print(glossary['tupla'])

print("\nPrueba condicional:")
print(glossary['prueba condicional'])

print("\nDiccionario:")
print(glossary['diccionario'])
