import re

text = "The quick fox jumps over the lazy dog"

#el "*" afecta al anterior operador, si lo encuentras, ta bien, sino no pasa nada. Dame la mayor cantidad
x = re.search("^The.*dog$", text)

if x:
    print("SI")

else:
    print("NO") 