class Calculater:
    def __init__(self, first_num, sign, second_num):             #тело класса 
        self.first_num = float(first_num)
        self.second_num = float(second_num)
        self.sign = sign
    def get_sign(self):             #калькулятор 
        if self.sign == "+":
            return float(self.first_num + self.second_num)
        elif self.sign == "-":
            return float(self.first_num - self.second_num)
        elif self.second_num != 0 and self.sign == "/":
            return float(self.first_num / self.second_num)
        elif self.sign == "*":
            return float(self.first_num * self.second_num)
        else:
            return "Error"
        
        


try:                                                   #тут типа проверки и тд 
    first_and_second_sign = Calculater(
        float(input("Введите первое число: ")), 
        (input("Введите знак: ")), 
        float(input("Введите второе число: "))
        

    )
except ValueError:                       
    print("Error")

try:
    print ( first_and_second_sign.get_sign())

except:
    print("Скорее всего вы ввели не цифры или попытались поделить на ноль")


#xd



    
    















