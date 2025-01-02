def teste(b):
    global a
    a = 8
    b += 4
    c = 2
    print(f'A Dentro vale {a}')
    print(f'B Dentro vale {b}')
    print(f'C Dentro vale {c}')





a = 5
teste(a)
print(f'A Fora vale {a}')