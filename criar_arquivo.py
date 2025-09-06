import os

def clearScreen() :
    os.system('cls' if os.name == 'nt' else 'clear')

def main() :
    clearScreen()
    nome_arquivo = input('Insira o nome do arquivo sem caracteres especiais e sem o tipo dele: ')
    nome_arquivo += '.txt'
    try: 
        with open(nome_arquivo, 'w', encoding='UTF-8') as arquivo :
            conteudo = input('Conteúdo do arquivo : ')
            arquivo.write(conteudo)
        
        print('Arquivo criado com sucesso!')
    except OSError: 
        print('Erro ao criar o arquivo!')

main()