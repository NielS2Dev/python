import time

def contador(inicio, fim, passo):
    print(f'Contagem de {inicio} até {fim} pulando de {passo} em {passo}')
    
    # Garantir que o passo seja positivo, caso contrário, tornar o passo positivo
    if passo < 0:
        passo = passo * -1  # ou passo *= -1

    # Se o passo for zero, definir como 1 para evitar divisão por zero
    if passo == 0:
        passo = 1  

    # Quando a contagem é crescente (fim maior que inicio)
    if fim > inicio:
        for c in range(inicio, fim + 1, passo):
            if c != fim:  # Se não for o último número
                print(f'{c} -> ', end='', flush=True)
                time.sleep(0.2)
            else:  # No último número
                print(f'{c}')  # Não coloca a seta no último número

    # Quando a contagem é decrescente (inicio maior que fim)
    elif inicio > fim:
        for c in range(fim, inicio + 1, passo):
            if c != inicio:  # Se não for o último número
                print(f'{c} -> ', end='', flush=True)
                time.sleep(0.2)
            else:  # No último número
                print(f'{c}')  # Não coloca a seta no último número

    print()  # Linha em branco após a contagem

# Testes
contador(1, 10, 2)  # Contagem de 1 a 10 com passo 2
contador(10, 0, 2)  # Contagem de 10 a 0 com passo 2 (decrescente)

# Entrada do usuário
print('Agora é sua vez')
inicio = int(input('Início: '))
fim = int(input('Fim:    '))
passo = int(input('Passo:  '))

contador(inicio, fim, passo)
 