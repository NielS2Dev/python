# create a program that has a function (def) which receives the year birth of a person as a parameter and return
# a literal value indicating whether the person has their voto danied, optinional, or mandatory in the elections


def voto(birth):
    from datetime import datetime
    year_now = (datetime.now().year)

    age = (year_now - birth)
    if 18 <= age <= 70:
        return 'Voto obrigatório!'
    elif age < 18:
        return 'Não vota'
    else:
        return 'Voto opcional'


year_birth = int(input('What is your year of birth: '))

print(voto(year_birth))

print(voto(int(input('Nascimento:   ')))) # oUTRA FORMA