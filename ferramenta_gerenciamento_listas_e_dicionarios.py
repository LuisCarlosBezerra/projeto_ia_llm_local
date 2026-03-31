# manipulação de listas
from buscar_na_LLM_local import classificar_sentimento_gerar_json
import json_repair

def obter_lista_linhas_do_arquivo(nome_arquivo):
    lista_linhas = []
    try:
        print(f'Criando lista de linhas à partir do arquivo {nome_arquivo}.txt...')
        with open(f'{nome_arquivo}.txt', 'r', encoding='utf-8') as file:
            for linha in file:
                lista_linhas.append(linha.strip())
        print(f'Lista de linhas criada com sucesso!')
    except Exception as e:
        print(f'Não foi possível criar a lista de linhas!\nDetalhes do erro: {e}')
    return(lista_linhas)

def obter_lista_dicionarios_com_avaliacao(lista_linhas):
    lista_dicionarios = []
    for linha in lista_linhas:
        resposta_bruta = classificar_sentimento_gerar_json(linha)
        #limpar os caracteres desnecessários antes de converter para dicionário python
        resposta_limpa = resposta_bruta.replace("```json\n", "").replace("```", "").replace("\n", " ").strip()
        
        try:
            print(f'Convertendo o conteúdo da lista para um dicionário Python')
            #convertendo para dicionário python. strict é utilizado para ignorar caracteres de controle "invisíveis". 
            #Já foi realizada uma verificação para retirada desses caracteres, mas caso algum passe não bloquerá a aplicação.
            dicionario = json_repair.loads(resposta_limpa, strict=False)
            lista_dicionarios.append(dicionario)
            print('Conversão para dicionário concluída!')
        except Exception as e:
            print("\n" + "="*40)
            print("❌ UM ERRO FOI IDENTIFICADO DURANTE A CONVERSÃO PARA JSON!")
            print(f"Erro técnico: {e}")
            print("TEXTO BRUTO RECEBIDO (usando repr para ver caracteres ocultos):")
            # A função repr() é mágica aqui: ela mostra exatamente como o Python enxerga a string
            print(repr(resposta_limpa)) 
            print("="*40 + "\n")

            lista_dicionarios.append(F'POSIÇÃO INVÁLIDA - ERRO: {e}')
            continue
    return (lista_dicionarios)

def informar_avaliacoes_e_texto(lista_dict):
    lista_avaliacoes = []
    texto = ""
    separador = "~#####~"
    for dicionario in lista_dict:
        #lista_avaliacoes.append(str(dicionario['avaliacao']))
        lista_avaliacoes.append(dicionario.get('avaliacao', 'avaliação inconsistente'))
        texto = texto + separador + str(dicionario)
    
    n_positivas = lista_avaliacoes.count('Positiva')
    n_negativas = lista_avaliacoes.count('Negativa')
    n_neutras = lista_avaliacoes.count('Neutra')

    return (n_positivas, n_negativas, n_neutras, texto)