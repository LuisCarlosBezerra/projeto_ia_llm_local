from ferramenta_criar_base import criar_arquivo_txt_por_request
from ferramenta_gerenciamento_listas_e_dicionarios import obter_lista_linhas_do_arquivo, obter_lista_dicionarios_com_avaliacao, informar_avaliacoes_e_texto

#DEFININDO CONSTANTES
URL = "https://cdn3.gnarususercontent.com.br/4790-python/Resenhas_App_ChatGPT.txt"
NOME_ARQUIVO = 'base_resenhas'



criar_arquivo_txt_por_request(NOME_ARQUIVO, URL)

lista_linhas = obter_lista_linhas_do_arquivo(NOME_ARQUIVO)

lista_dicionarios = obter_lista_dicionarios_com_avaliacao(lista_linhas)

pos, neg, neu, tex = informar_avaliacoes_e_texto(lista_dicionarios)

print(f'Informações gerais:\nAVALIAÇÕES POSITIVAS: {pos}\nAVALIAÇÕES NEGATIVAS: {neg}\nAVALIAÇÕES NEUTRAS: {neu}\nTEXTO GERADO: {tex}\n')
    
