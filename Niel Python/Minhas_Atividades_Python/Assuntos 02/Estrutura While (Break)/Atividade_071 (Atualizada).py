# Crie um programa que simule o funciomaneto de um caixa eletrônica. 
# No início, pergunte ao usuário qual será o valor a ser sacado (numero inteiro) e o programa vai informar 
# quantas cédulas de cada valor serão entregues.
#OBS: Considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.


while True:
    v = int(input('Digite o valor que você deseja sacar:    '))

    notas_cinquenta = v // 50
    sobra_dos_cinquenta = v % 50

    notas_vinte = sobra_dos_cinquenta // 20
    sobra_dos_vinte = sobra_dos_cinquenta % 20

    notas_dez = sobra_dos_vinte // 10
    sobra_dos_dez = sobra_dos_vinte % 10

    notas_um = sobra_dos_dez // 1

    if notas_cinquenta > 0:
        print(f'Você usará {notas_cinquenta} cédula(s) de R$50')
    if notas_vinte > 0:
        print(f'Você usará {notas_vinte} cédula(s) de R$20')
    if notas_dez > 0:
        print(f'Você usará {notas_dez} cédula(s) de R$10')
    if notas_um > 0:
        print(f'Você usará {notas_um} cédula(s) de R$1')

    opcao = input('Deseja sacar outro valor? (s/n): ').strip().lower()
    if opcao != 's':
        break

print('Obrigado por usar o BDN2!')
