def input_de_eleitores():
    while True:
        try:
            quant = int(input('Quantos eleitores estão presentes na sessão?\n'))
            if quant <= 0:
                print('Quantidade inválida para o programa.')
            else:
                print('Eleitores Cadastrados.')
                return quant
        except ValueError:
            print('Quantidade Inválida para o programa.')


def leitura_de_votos(n):
    votos = {'Candidato 1': 0, 'Candidato 2': 0, 'Candidato 3': 0, 'Voto Nulo': 0}
    for x in range(1, n + 1):
        while True:
            try:
                voto = int(input('''Qual candidato merece seu voto?\n[1] Candidato 1\n[2] Candidato 2\n[3] Candidato 3\n[4] Voto Nulo
Digite seu voto: '''))
                if voto < 1 or voto > 4:
                    print('Voto inválido para o programa.')
                    print()
                else:
                    if voto == 1:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Candidato 1'] += 1
                        break
                    elif voto == 2:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Candidato 2'] += 1
                        break
                    elif voto == 3:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Candidato 3'] += 1
                        break
                    else:
                        print('Voto cadastrado com sucesso!')
                        print()
                        votos['Voto Nulo'] += 1
                        break
            except ValueError:
                print('Voto inválido para o programa.')
                print()
    return votos


def analise_dos_votos(dct):
    for k, v in dct.items():
        print(f'{k}: {v} voto(s).')
    chave_vencedor = max(dct, key=dct.get)
    vencedor = (chave_vencedor, dct[chave_vencedor])
    return vencedor