acl = int(input("Ingrese número de ACL: "))

if acl >= 1 and acl <= 99:
    print("ACL Estandar")
elif acl >= 100 and acl <= 199:
    print("ACL Extendida")
elif acl >= 1300 and acl <= 1399:
    print("ACL Estandar")
elif acl >= 2000 and acl <= 2699:
    print("ACL Extendida")
else:
    print("Valor inválido")
