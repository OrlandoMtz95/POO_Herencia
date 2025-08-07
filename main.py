import clases

persona = clases.persona()
persona.setnombre("Orlando")
persona.setapellidos("Martínez")
persona.setaltura("175cm")
persona.setedad("29 años")

print(f"La persona es: {persona.getnombre()} {persona.getapellidos()}")
print(persona.hablar())

print("-----------------------------------------------------------------------")

informatico = clases.informatico()
informatico.setnombre("Carlos")
informatico.setapellidos("Martinez")

print(f"El informatico es: {informatico.getnombre()} {informatico.getapellidos()}")
print(informatico.getlenguajes())
print(informatico.caminar())
print(informatico.experiencia)

print("-----------------------------------------------------------------------")

tecnico = clases.tecnicoredes()
tecnico.setnombre("Marco")
print(tecnico.auditarredes,tecnico.getnombre(),tecnico.getlenguajes())