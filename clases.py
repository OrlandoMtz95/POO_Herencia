"""
Herencia: 
    Es la posibilidad de compartir atributos y métodos entre clases y que diferentes clases 
    hereden de otras

"""

class persona:
    """
    nombre
    apellidos
    altura
    edad
    """
    def getnombre(self):
        return self.nombre
    
    def getapellidos(self):
        return self.apellidos
    
    def getaltura(self):
        return self.altura
    
    def getedad(self):
        return self.edad
    
    def setnombre(self,nombre):
        self.nombre = nombre

    def setapellidos(self, apellidos):
        self.apellidos = apellidos

    def setaltura(self, altura):
        self.altura = altura
    
    def setedad(self, edad):
        self.edad = edad

    def hablar(self):
        return "Estoy hablando"
        
    def caminar(self):
        return "estoy caminando"
    
    def dormir(self):
        return "estoy durmiendo"
    
class informatico(persona):
    """
    lenguajes
    experiencia
    """

    def __init__(self):
        self.lenguajes = "HTML, CSS, JAVA, PHP"
        self.experiencia = 5
        
    def getlenguajes(self):
        return self.lenguajes
    
    def aprender(self,lenguajes):
        self.lenguajes = lenguajes
        return self.lenguajes
    
    def programar(self):
        return "estoy programando"
    
    def repararpc(self):
        return "He reparado tu ordenador"
    
class tecnicoredes(informatico):

    def __init__(self):
        super().__init__()
        self.auditarredes = "Experto"
        self.experienciaredes = 15

    def auditoria(self):
        return "Estoy auditando una red"