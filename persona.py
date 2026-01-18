class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    def descripcion(self):
        return "Soy una persona"

    def get_nombre(self):
        return self.__nombre


class Estudiante(Persona):
    def __init__(self, nombre, edad, carrera):
        super().__init__(nombre, edad)
        self.carrera = carrera

    def descripcion(self):
        return f"Soy estudiante de {self.carrera}"