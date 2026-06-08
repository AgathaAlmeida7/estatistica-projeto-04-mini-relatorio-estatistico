import pandas as pd

objetivo_pesquisa="""
Analisar hábitos de uso de redes sociais entre estudantes e identificar possiveis impactos no tempo de estudo e bem-estar.
"""

perguntas_pesquisa=[
    "Quantas horas por dia voce utiliza redes sociais?",

    "Qual rede social voce utiliza com mais frequencia?",

    "Voce costuma utilizar redes sociais durante os estudos?",

    "Como voce avalia seu nivel de dependencias das redes sociais",

    "Voce acredita que redes sociais afetam sua produtividade?"
]


#construca do dataset estatistico

#modelagem dos dados->planejamento como as informacoes serao organizadas
#toda analise começa pela a estrutura dos dados

#ESTRUTURA TABULAR DO DATASET,COLUNAS SERAO BASEADAS NAS PERGUNTAS

#colunas

#1-horas_redes_sociais
#2-rede_favorita
#3-usa_durante_estudos
#4-nivel_dependencia
#5-impacto_produtividade

# 1- quantitativa continua
# 2- qualitativa nominal
# 3- qualitativa nominal
# 4- qualitativa ordinal
# 5- qualitativa ordinal

#cada variavel vai possuir analises diferentes
#e nisso entra tipos de graficos representativos?


#ADICIONANDO O DICIONARIO DO DATASET

dados_pesquisa={
    "Horas_redes_sociais":[
        2,5,7,3,6,
        4,8,1,5,6,
        2,7,9,3,4,
        5,6,2,8,7,
        3,4,5,6,2,
        7,8,3,5,4
    ],
    "Rede_favorita":[
        "instagram","tiktok","instagram","whatsapp","tiktok",
        "instagram","tiktok","whatsapp","instagram","tiktok",
        "instagram","tiktok","instagram","whatsapp","instagram",
        "tiktok","instagram","whatsapp","tiktok","instagram",
        "instagram","whatsapp","tiktok","instagram","whatsapp",
        "tiktok","instagram","whatsapp","instagram","tiktok"
    ],
    "Usa_durante_estudos":[
        "as vezes","sim","sim","nao","sim",
        "as vezes","sim","nao","as vezes","sim",
        "nao","sim","sim","as vezes","nao",
        "sim","as vezes","nao","sim","sim",
        "as vezes","nao","sim","as vezes","nao",
        "sim","sim","as vezes","nao","sim"
    ],
    "Nivel_dependencia":[
       "baixo","moderado","alto","baixo","alto",
        "moderado","alto","baixo","moderado","alto",
        "baixo","alto","alto","moderado","baixo",
        "moderado","alto","baixo","alto","alto",
        "moderado","baixo","moderado","alto","baixo",
        "alto","alto","moderado","baixo","moderado"
    ],

    "Impacto_produtividade":[
        "baixo","moderado","alto","nenhum","alto",
        "moderado","alto","nenhum","moderado","alto",
        "baixo","alto","alto","moderado","baixo",
        "moderado","alto","nenhum","alto","alto",
        "moderado","baixo","moderado","alto","nenhum",
        "alto","alto","moderado","baixo","moderado"
    ]
}

#obs: cada posicao esta representando um estudante
#pesquisas reais nao so analisam numeros, mas tambem habitos, comportamentos,percepcoes,impactos subjetivos


#TRANSFORMAR DADOS BRUTOS EM ESTRUTURA ANALITICA OFICIAL

#DATAFRAME->TABELA ESTATISTICA ESTRUTURADA
#planilha inteligente,tabela estatistica,mini banco de dados,estrutura de analise

df=pd.DataFrame(dados_pesquisa)
#transformando dicionario python, em tabela estatistica pandas
#coluna->variavel estatistica
#linha->estudante/respondente

print(df.to_string(index=False))


#INTERPRETAÇÃO ESTATISTICA
#entendendo a estrutura do dataset
#o que observar na tabela?

#cada linha->um estudante
#cada coluna-> variavel estatistica
#os valores-> respostas da pesquisa

#o trabalho do analista é transformar dados em interpretação

#EXPORTANDO O CSV

df.to_csv(
    "data/processed/mini_relatorio_estatistico.csv",
    index=False
)
#criando um dataset profissional reutilizavel

#ESCREVER ANALISES ESTATISTICAS REAIS

#ANALISAR MEDIA DE HORAS DE USO

media_horas=df["Horas_redes_sociais"].mean()
print("\nMedia de horas de uso das redes sociais:")
print(media_horas)
#men()->calcula a hora estatistica
print(
    f"\n Os estudantes utilizam redes sociais "
    f" Em media {media_horas:.1f} horas por dia"
)


#FREQUENCIA DE REDES SOCIAIS

frequencia_redes=df["Rede_favorita"].value_counts()
print("\n Frequencia  das redes sociais favoritas:")
print(frequencia_redes)

print(
    "\n Instagram e tik tok aparecem entre"
    "as redes sociais mais utilizadas  pelos estudantes"
)


dependencia=df["Nivel_dependencia"].value_counts()
print("\n Nivel de dependencia das redes sociais:")
print(dependencia)
print(
    "\n Grande parte dos estudantes relatou"
    "nivel moderado ou alto de dependencia das redes sociais"
)


impacto=df["Impacto_produtividade"].value_counts()
print("\n Impacto das redes sociais na produtividade:")
print(impacto)


print(
    "\n Os dados indicam que muito estudantes"
    "percebem impacto moderado ou alto" 
    "das redes sociais na produtividade"
)



print("\nCONCLUSAO ESTATISTICA:")

print(
    "\nOs resultados indicam que os estudantes "
    "utilizam redes sociais de forma frequente, "
    "com média próxima de 5 horas diárias."
)

print(
    "\nInstagram e TikTok aparecem como "
    "as plataformas mais utilizadas."
)

print(
    "\nGrande parte dos participantes relatou "
    "nível moderado ou alto de dependência "
    "das redes sociais."
)

print(
    "\nOs dados também sugerem percepção "
    "de impacto das redes sociais "
    "na produtividade e no tempo de estudo."
)

print("\nPOSSIVEIS VIESES E LIMITACOES:")

print(
    "\nA pesquisa utiliza respostas simuladas, "
    "o que pode reduzir o realismo dos resultados."
)

print(
    "\nA quantidade de participantes analisados "
    "é pequena e não representa toda a população."
)

print(
    "\nAlgumas respostas dependem da percepção "
    "subjetiva dos participantes."
)

print(
    "\nTambem pode existir viés comportamental, "
    "em que participantes minimizam ou exageram "
    "seus hábitos de uso das redes sociais."
)