nbre=int(input("entrer un nombre de votre choix"))

nbres=(0,1,2,3,4,5,6,7,8,9,10)
print(f"la table de multiplication de {nbre} est ")
for i in nbres:
     resultat=nbre*i
     print(f"{nbre}*{i} = " , resultat)
if nbre%2==0:
     print(" ce nombre est pair")
else:
  print(" ce nombre est impair")   
     
