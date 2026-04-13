a=int(input("Введіть число a"))
b=int(input("Введіть число b"))
quest=str(input("Яку дію ти хочеш виконати?"))

if quest=="+":
   c=a+b
   print(c)
if quest=="-":
   c=a-b
   print(c)
if quest=="*":
   c=a*b
   print(c)
if quest == "/":
   c=a/b
   print(c)
if b==0:
   print("Ділення на нуль")