# Extra Exercise: Tuple Statistics
# Make a tuple containing five numbers of your choice. Use min(), max(), and
# sum() to inspect the values in the tuple. Then use a for loop to print each
# number in the tuple.

numbers = (3, 11, 9, 8, 10)

print(f"Esta es la tupla: {numbers}\n")

print(f"Numero minimo de la tupla: {min(numbers)}\n")
print(f"Numero maximo de la tupla: {max(numbers)}\n")
print(f"Suma total de los numeros de la tupla: {sum(numbers)}\n")

print("Todos los valores de los elementos de la tupla:")
for number in numbers:
    print(number)
