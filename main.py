from modelos.persona import Persona, Estudiante
from servicios.servicio import Servicio

p = Persona("Ana", 30)
e = Estudiante("Luis", 20, "Ingeniería")

s = Servicio()
s.mostrar(p)
s.mostrar(e)