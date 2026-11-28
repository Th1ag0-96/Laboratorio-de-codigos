#Sequencia de Fibonacci
F1 = 0
F2 = 1
print(F1,F2, end =" ")
for contador in range (1,15):
    F3 = F1 + F2
    F1 = F2
    F2 = F3
    print(F3, end = " ")
