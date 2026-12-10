dinhero=int(input("me fale quanto dinhero vc tem"))
if dinhero >= 60000:
    print("se aposenta cara")
else:
    falta = 60000 - dinhero
    print("ainda falta", falta,"vai trabalhar!!!")