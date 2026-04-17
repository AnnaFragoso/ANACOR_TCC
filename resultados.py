import pandas as pd
import prince
import os
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency
from adjustText import adjust_text

# =========================
# 1. Ler dados
# =========================
df = pd.read_excel("Questionário UX.xlsx")

# Limpar nomes das colunas
df.columns = df.columns.str.strip()

# =========================
# MAPEAMENTO (DE/PARA)
# =========================

mapa_variaveis = {
    "Durante o uso, o quão calmo se sentiu?": "Estado_Emocional",
    "Facilidade de compreensão do processo:": "Compreensão",
    "Motivação para concluir o agendamento:": "Motivação",
    "Interesse durante o uso:": "Interesse",
    "Sensação ao finalizar o agendamento:": "Satisfação",
    "Segurança para realizar o agendamento sozinho:": "Confiança",
    "Em que medida a aparência do sistema contribuiu para uma experiência agradável?": "Estética",
    "Após realizar uma ação, quão claro foi o retorno do sistema?": "Feedback",
    "O caminho para agendar uma consulta exigiu:": "Esforço",
    "Durante o processo, você sentiu que estava progredindo no agendamento?": "Progresso",
    "Você sentiu que tinha controle sobre as ações durante o uso?": "Controle",
    "A quantidade de informações ou opções durante o uso foi:": "Complexidade",
    "Você sentiu vontade de continuar usando o sistema após concluir o agendamento?": "Intenção_Uso",
    "Eu usaria esse sistema para agendar consultas reais": "Adoção",
    "Em que medida preferiria usar esse sistema em vez de outros": "Preferência",
    "Mensagens de incentivo aumentariam minha motivação": "Incentivo",
    "Benefícios (como cupons ou vantagens) tornam o uso mais interessante": "Recompensa"
}

# Renomear colunas
df.rename(columns=mapa_variaveis, inplace=True)

# =========================
# 2. Limpeza de dados
# =========================

# Remover espaços extras dos valores das células
df = df.map(lambda x: x.strip() if isinstance(x, str) else x)

# Substituir vazio por NaN
df.replace("", pd.NA, inplace=True)

# =========================
# 3. Função de categorização
# =========================
def categorizar(valor):
    if valor in ["Nada", "Pouco", "Muito confusa", "Nenhum controle", "Nada fácil"]:
        return "Baixo"
    elif valor in ["Moderadamente", "Moderadamente fácil", "Esforço moderado"]:
        return "Médio"
    elif valor in ["Muito", "Muito fácil", "Nenhum esforço", "Muito claro"]:
        return "Alto"
    else:
        return valor

# =========================
# 4. PARES DEFINIDOS
# =========================

pares = [
    # 1. Gamificação × Intenção de uso
    ("Motivação para concluir o agendamento: ",
     "Eu usaria esse sistema para agendar consultas reais "),

    ("Mensagens de incentivo aumentariam minha motivação",
     "Você sentiu vontade de continuar usando o sistema após concluir o agendamento?"),

    ("Benefícios (como cupons ou vantagens) tornam o uso mais interessante",
     "Em que medida preferiria usar esse sistema em vez de outros"),

    # 2. Gamificação × Engajamento
    ("Motivação para concluir o agendamento:",
     "Interesse durante o uso:"),

    # 3. Usabilidade × Intenção de uso
    ("Facilidade de compreensão do processo:",
     "Eu usaria esse sistema para agendar consultas reais "),

    ("O caminho para agendar uma consulta exigiu:",
     "Você sentiu vontade de continuar usando o sistema após concluir o agendamento?"),

    # 4. Emoção × Engajamento
    ("Durante o uso, o quão calmo se sentiu?",
     "Interesse durante o uso:"),

    # 5. Estética × Satisfação
    ("Em que medida a aparência do sistema contribuiu para uma experiência agradável?",
     "Sensação ao finalizar o agendamento:"),

    # 6. Progresso × Motivação
    ("Durante o processo, você sentiu que estava progredindo no agendamento?",
     "Motivação para concluir o agendamento:"),
    # USABILIDADE

    # 1. Clareza × Facilidade
    ("Após realizar uma ação, quão claro foi o retorno do sistema?",
     "Facilidade de compreensão do processo:"),

    # 2. Controle × Segurança
    ("Você sentiu que tinha controle sobre as ações durante o uso?",
     "Segurança para realizar o agendamento sozinho:"),

    # 3. Esforço × Facilidade
    ("O caminho para agendar uma consulta exigiu: ",
     "Facilidade de compreensão do processo: "),

    # 4. Progresso × Controle
    ("Durante o processo, você sentiu que estava progredindo no agendamento? ",
     "Você sentiu que tinha controle sobre as ações durante o uso?"),

    ("Após realizar uma ação, quão claro foi o retorno do sistema?", "Motivação para concluir o agendamento:"),
    ("O caminho para agendar uma consulta exigiu:", "Eu usaria esse sistema para agendar consultas reais"),

]

# Converter pares para variáveis
pares_convertidos = []

for col1, col2 in pares:
    c1 = mapa_variaveis.get(col1.strip(), col1.strip())
    c2 = mapa_variaveis.get(col2.strip(), col2.strip())
    pares_convertidos.append((c1, c2))

pares = pares_convertidos
# =========================
# 5. Loop de análise e Geração de Resultados
# =========================

# Criar pasta para os resultados
pasta_saida = "resultados_analises"
os.makedirs(pasta_saida, exist_ok=True)

for i, (col1_raw, col2_raw) in enumerate(pares):
    # Limpar espaços dos nomes das colunas ao acessar do par
    col1 = col1_raw.strip()
    col2 = col2_raw.strip()

    print("\n" + "="*60)
    print(f"Análise: {col1}  X  {col2}")
    print("="*60)

    # Selecionar dados
    df_temp = df[[col1, col2]].copy()

    # Remover linhas vazias
    df_temp.dropna(inplace=True)

    # Aplicar categorização
    df_temp[col1] = df_temp[col1].apply(categorizar)
    df_temp[col2] = df_temp[col2].apply(categorizar)

    # Criar tabela
    tabela = pd.crosstab(df_temp[col1], df_temp[col2])

    print("\nTabela de Contingência:\n")
    print(tabela)

    # Validar tabela
    if tabela.shape[0] < 2 or tabela.shape[1] < 2:
        print("\n Dados insuficientes para análise!")
        continue

    # 3. Rodar análise de correspondência
    ca = prince.CA(n_components=2)
    ca = ca.fit(tabela)

    row_coords = ca.row_coordinates(tabela)
    col_coords = ca.column_coordinates(tabela)

    # =========================
    # Qui-Quadrado
    # =========================
    chi2, p, dof, expected = chi2_contingency(tabela)

    print("\nQui-Quadrado:")
    print(f"Chi2 = {chi2:.4f}")
    print(f"p-valor = {p:.4f}")

    if p < 0.05:
        print("✅ Associação significativa")
    else:
        print("❌ Sem associação significativa")

    # =========================
    # Análise de Correspondência
    # =========================
    ca = prince.CA(n_components=2)
    ca = ca.fit(tabela)

    print("\nInércia explicada:")
  
    explained_inertia = ca.eigenvalues_ / ca.eigenvalues_.sum()
    print(explained_inertia)

    print("\nCoordenadas (linhas):")
    print(ca.row_coordinates(tabela))

    print("\nCoordenadas (colunas):")
    print(ca.column_coordinates(tabela))

    # =========================
    # Salvar resultados
    # =========================
    nome_analise = f"analise_{i+1}"
    pasta_analise = os.path.join(pasta_saida, nome_analise)
    os.makedirs(pasta_analise, exist_ok=True)

    # =========================
    # Gráfico 
    # =========================

    plt.figure(figsize=(8, 6))

    # Inércia
    inercias = ca.eigenvalues_ / ca.eigenvalues_.sum()

    texts = []

    # Pontos das Linhas (variável 1)
    plt.scatter(
        row_coords[0],
        row_coords[1],
        label=col1,
        marker='o'
    )

    for i_row, txt in enumerate(row_coords.index):
        x = row_coords.iloc[i_row, 0]
        y = row_coords.iloc[i_row, 1]
        texts.append(plt.text(x, y, txt, fontsize=9))

    # Pontos das COLUNAS (variável 2)
    plt.scatter(
        col_coords[0],
        col_coords[1],
        label=col2,
        marker='s'
    )

    for i_col, txt in enumerate(col_coords.index):
        x = col_coords.iloc[i_col, 0]
        y = col_coords.iloc[i_col, 1]
        texts.append(plt.text(x, y, txt, fontsize=9))

    # Ajuste dos textos
    adjust_text(
        texts,
        arrowprops=dict(arrowstyle='-', lw=0.5)
    )

    # Linhas centrais
    plt.axhline(0, linewidth=1)
    plt.axvline(0, linewidth=1)

    # Ajuste automático dos limites
    x_min = min(row_coords[0].min(), col_coords[0].min())
    x_max = max(row_coords[0].max(), col_coords[0].max())
    y_min = min(row_coords[1].min(), col_coords[1].min())
    y_max = max(row_coords[1].max(), col_coords[1].max())

    margem = 0.5
    plt.xlim(x_min - margem, x_max + margem)
    plt.ylim(y_min - margem, y_max + margem)

    # Eixos com porcentagem
    plt.xlabel(f"Dimensão 1 ({inercias[0]*100:.1f}% da inércia)")
    plt.ylabel(f"Dimensão 2 ({inercias[1]*100:.1f}% da inércia)")

    # Título com as variáveis
    plt.title(f"Análise de Correspondência entre {col1} e {col2}")

    # Legenda
    plt.legend()

    # Grade
    plt.grid(True, linestyle='--', linewidth=0.5)

    # Layout sem cortes
    plt.tight_layout()

    # Salvar imagem em alta qualidade
    caminho_img = os.path.join(pasta_analise, "grafico.png")
    plt.savefig(caminho_img, dpi=300, bbox_inches='tight')

    plt.close()
