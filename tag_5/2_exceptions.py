"""
Mehrere Except-Blöcke und finally

Wenn die Operation komplex ist und mehrere Fehler auftreten
könnne, häufig auch Fehler, die wir nicht kennen anfangs,
kann es sinnvoll sein, mehrere except-Blöcke zu definieren.
"""

x = 4
result = None

try:
    result = x / 4
except ZeroDivisionError as e:
    print(str(e))
except NameError as e:
    print(str(e))
except Exception as e:
    print(str(e))
else:
    print("=> keine Exception aufgetreten", result)
finally:
    print("Ich werde immer ausgeführt, auch wenn keine Exception ")

if result is not None:
    print("Es gab ein Ergenbis")
