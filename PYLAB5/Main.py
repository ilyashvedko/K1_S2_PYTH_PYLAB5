from aux5 import f1, f2
while True:
    MyStr = input("Введите символьную строку: ")
    StrSplit = MyStr.split()
    if len(StrSplit) % 2 == 0:
        break
    else:
        print("Error")
        continue
print(StrSplit)
MyDict = {StrSplit[i]:StrSplit[i+1] for i in range(0,len(StrSplit),2)}
print("Исходная строка: ", MyStr)
print("Вводимый словарь: ", MyDict)
NewDict = f2(MyDict)
print("Преобразованный словарь: ", NewDict)
List = [value for key, value in NewDict.items() if 'gg' in key]
print("Слова с удвоенным символом gg",List)