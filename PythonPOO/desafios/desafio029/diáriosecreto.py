from rich import print


class DiárioSecreto:

    def __init__(self, código = 'CeV!@'):
        self.__diario = []
        self.__senha = código.strip()

    def escrever(self, texto):
        if isinstance(texto, str) and len(texto) > 0:
            self.__diario.append(texto.strip())

    
    def ler(self, senha):
        if senha != self.__senha:
            raise PermissionError(f'Você não pode ler meu diário. Senha Inválida.')
        else:
            text = '[green]Diário Secreto:[/]\n'
            if self.__diario:
                for d in self.__diario:
                    text += f'- {d}\n'
            else:
                return f'Não há nada no diário.'
            return text
        
    @property
    def senha(self):
        raise PermissionError(f'Ninguém tem permissão de ver a senha.')
    
    @senha.setter
    def senha(self, novasenha):
        pass