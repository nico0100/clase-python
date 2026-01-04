import modulos_saludar as m_saludar

saludo = m_saludar.saludar("Nicolás")
print(saludo)

from modulos_saludar import saludar # de este archivo solo quiero importar la  función "saludar"
saludo1 = saludar("Brian")
print(saludo1)

# # para ver las propiedades y métodos del namespace 
# print(dir(namespace))