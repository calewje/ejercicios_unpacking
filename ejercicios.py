""" Ejercicio 1 """

estudiantes = [
    ("Ana", 85, 90, 78, 92),
    ("Luis", 88, 76, 95),
    ("Carlos", 100, 98),
    ("María", 70, 80, 75, 85, 90)
]

resultado = {}

for estudiante in estudiantes:
    nombre, *calificaciones = estudiante   
    
    promedio = sum(calificaciones) / len(calificaciones)
    maximo = max(calificaciones)
    minimo = min(calificaciones)
    
    resultado[nombre] = {
        "promedio": promedio,
        "max": maximo,
        "min": minimo
    }

mejor_estudiante = ""
mejor_promedio = 0

for nombre, datos in resultado.items():  
    if datos["promedio"] > mejor_promedio:
        mejor_promedio = datos["promedio"]
        mejor_estudiante = nombre



print("Diccionario final:")
print(resultado)
print(f"El estudiante con mejor promedio es: {mejor_estudiante}")
print(f"\nEl estudiante con mejor promedio es: {mejor_estudiante}")


""" Ejercicio 2 """

transacciones = [
    ("2024-01-10", "Ana", "deposito", 5000, "MXN"),
    ("2024-01-12", "Luis", "retiro", 1500, "MXN"),
    ("2024-01-15", "Ana", "retiro", 2000, "MXN"),
    ("2024-01-18", "Carlos", "deposito", 7000, "MXN")
]

balances = {}

for fecha, cliente, tipo, monto, moneda in transacciones: 
    
    if cliente not in balances:
        balances[cliente] = 0
    
    if tipo == "deposito":
        balances[cliente] += monto
    else:
        balances[cliente] -= monto

print("Balance final por cliente:")
print(balances)

mejor_cliente = ""
mayor_balance = float("-inf")

for cliente, balance in balances.items(): # unpacking del diccionario
    if balance > mayor_balance:
        mayor_balance = balance
        mejor_cliente = cliente

print(f"\nEl cliente con mayor balance es: {mejor_cliente}")





""" Ejercicio 3 """

config_base = {
    "host": "localhost",
    "port": 3306,
    "debug": False
}

config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}

config_final_desarrollo = {**config_base, **config_desarrollo}

print("Configuración Desarrollo:")
print(config_final_desarrollo)

config_final_produccion = {**config_base, **config_produccion}

print("\nConfiguración Producción:")
print(config_final_produccion)



def conectar(host, port, debug, log_level="info"):
    print(f"""
    Conectando a:
    Host: {host}
    Puerto: {port}
    Debug: {debug}
    Nivel Log: {log_level}
    """)

conectar(**config_final_desarrollo)  
