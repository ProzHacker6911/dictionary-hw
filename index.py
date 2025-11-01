data = {"a": 10, "b": 20, "c": 10, "d": 30, "e": 10}
value = int(input("Enter value to find frequency: "))
frequency = list(data.values()).count(value)
print("The value ",value," appears ",frequency," time(s) in the dictionary.")