#gerar o arquivo .txt
import requests

def criar_arquivo_txt_por_request(nome_arquivo, url):
    # 1. Baixando o conteúdo bruto
    try:
        print(f'1 - Acessando a URL...')
        resposta = requests.get(url)
        print(f'URL acessada com sucesso!')
    except Exception as e:
        print(f'Falha ao acessar a URL! \nDetalhes do erro: {e}')

    try:
        print(f'2 - Realizando encoding para utf-8...')
        resposta.encoding = 'utf-8'
        print(f'Encoding realizado com sucesso com sucesso!')
    except Exception as e:
        print(f'Falha ao acessar a URL! \nDetalhes do erro: {e}')

    # 3. Imprimindo as primeiras 5 linhas para testar
    print("--- Texto (UTF-8) (prévia) ---")
    print(resposta.text[:500])

    try:
        #O texto gerado acima, quando salvo produz linhas vazias.
        # salvando as linhas separadamente em uma lista, para filtrar somente as que não estão vazias
        print(f'3 - Criando o arquivo .txt ...')
        lista_linhas_request = resposta.text.splitlines()
            
        #criando uma estrutura para verificar cada linha se há conteúdo
        linhas_limpas = []
        for linha in lista_linhas_request:
            if linha.strip():
                linhas_limpas.append(linha.strip())

        texto_final = '\n'.join(linhas_limpas)

        with open(f'{nome_arquivo}.txt', 'w', encoding='utf-8') as file:
            file.writelines(texto_final)

        print(f'Arquivo {nome_arquivo} criado com sucesso')
    except Exception as e:
        print(f'Falha ao criar o arquivo!\nDetalhes do erro: {e}')