import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

base_url = os.getenv("BASE_URL_LLM_LOCAL")
api_key = os.getenv("API_KEY_LM_STUDIO")
client_openai = OpenAI(
    base_url=base_url,
    api_key=api_key
)

def classificar_sentimento_gerar_json(texto):
    try:
        print('Criando as chaves do dicionário e obtendo a classificação de sentimento...')
        resposta = client_openai.chat.completions.create(
            model='google/gemma-3-1b',
            messages=[
        {
            "role": "system", 
            "content": "Você é um especialista em Processamento de Linguagem Natural (NLP) e tradutor poliglota experiente. Sua missão é extrair dados, traduzir textos com precisão rigorosa e analisar sentimentos, retornando EXCLUSIVAMENTE um formato JSON válido."
        },
        {
            "role": "user", 
            "content": f"""Analise o texto fornecido e extraia as informações seguindo ESTRITAMENTE as regras abaixo.

            REGRAS DE EXTRAÇÃO:
            O texto segue o padrão: ID$USUARIO$RESENHA
            1. 'id': O número presente entre o início do texto e o primeiro '$'.
            2. 'usuario': O nome contido entre o primeiro '$' e o segundo '$'.
            3. 'resenha_original': O texto contido após o segundo '$' até o final.
            4. 'resenha_pt': Traduza o conteúdo da 'resenha_original' OBRIGATORIAMENTE para o Português do Brasil (PT-BR). Independente do idioma de origem (seja sueco, inglês, espanhol, etc.), a saída nesta chave deve ser em Português.
            5. 'avaliacao': Classifique o sentimento da resenha em uma única palavra: 'Positiva', 'Neutra' ou 'Negativa'. Analise o contexto da tradução cuidadosamente para não errar a classificação.

            REGRA DE FORMATAÇÃO: NUNCA utilize aspas duplas (") dentro dos valores do JSON. Se precisar usar aspas no texto da resenha ou da tradução, substitua obrigatoriamente por aspas simples (').
            
            EXEMPLO DE ENTRADA:
            53409593$Safoan Riyad$J'aimais bien ChatGPT. Mais la dernière mise à jour a tout gâché. Elle a tout oublié.

            EXEMPLO DE SAÍDA ESPERADA:
            {{
            "id": "53409593",
            "usuario": "Safoan Riyad",
            "resenha_original": "J'aimais bien ChatGPT. Mais la dernière mise à jour a tout gâché. Elle a tout oublié.",
            "resenha_pt": "Eu gostava do ChatGPT. Mas a última atualização estragou tudo. Ele esqueceu tudo.",
            "avaliacao": "Negativa"
            }}

            ATENÇÃO: Retorne APENAS o objeto JSON. Não utilize formatação markdown (como ```json), não adicione saudações, nem qualquer outro texto antes ou depois das chaves.

            TEXTO: {texto}
            """}
            ],
            temperature=0.2,
            max_tokens=800,
        )
    except Exception as e:
        print(f'Falha durante o processo!\nDetalhes do erro: {e}')

    return(resposta.choices[0].message.content)