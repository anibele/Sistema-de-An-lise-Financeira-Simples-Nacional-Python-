import pandas as pd

# --- CONFIGURAÇÃO ---
# Nome do arquivo Excel que será utilizado como base de dados
BASE_ORIGINAL = "Arquivos Lista de Contas - Alunos.xlsx"


def carregar_e_classificar_dados():
    """
    Lê a planilha e classifica os itens em receita, custo ou despesa com base 
    no número do item, mantendo os sinais originais.
    """
    
    # Lê a aba "Simples Nacional" do arquivo Excel
    df = pd.read_excel(BASE_ORIGINAL, sheet_name='Simples Nacional')
    
    # Cria um novo DataFrame apenas com as colunas necessárias
    df_limpo = pd.DataFrame()
    
    # Pega a segunda coluna da planilha (índice 1)
    # e salva como "Conta Contábil"
    df_limpo["Conta Contábil"] = df.iloc[:, 1]
    
    # Pega a terceira coluna (índice 2)
    # Converte os valores para número
    # Caso exista texto inválido, transforma em NaN
    df_limpo["Valor"] = pd.to_numeric(df.iloc[:, 2], errors='coerce')
    
    # Remove linhas onde o valor é vazio/NaN
    # Depois reorganiza os índices do DataFrame
    df_limpo = df_limpo.dropna(subset=["Valor"]).reset_index(drop=True)
    
    # Classificação simples por número do item
    classificacoes = []
    
    # Percorre todas as linhas do DataFrame
    for i in range(len(df_limpo)):
        
        # Como o índice começa em 0,
        # soma 1 para representar o número real do item
        num_item = i + 1
        
        # Itens 1 e 2 são classificados como receita
        if num_item in [1, 2]:
            classificacoes.append("receita")
            
        # Itens 5 e 6 são classificados como custo
        elif num_item in [5, 6]:
            classificacoes.append("custo")
            
        # Todos os demais itens são classificados como despesa
        else:
            classificacoes.append("despesa")
            
    # Adiciona a lista de classificações ao DataFrame
    df_limpo["Classificação"] = classificacoes
    
    # Retorna o DataFrame final já tratado
    return df_limpo


def calcular_e_mostrar_indicadores(df):
    """
    Aplica as fórmulas baseadas nos blocos da planilha usando os sinais originais.
    """
    
    # Converte a coluna "Valor" para uma lista comum do Python
    valores = df["Valor"].tolist()

    # 1. Receita Líquida utilizando os números 1, 2, 3 e 4
    # índices 0 até 3
    receita_liquida = sum(valores[0:4])
    
    # 2. Margem de Contribuição utilizando os números 5 e 6
    # índices 4 e 5
    margem_contribuicao = receita_liquida + sum(valores[4:6])
    
    # 3. Resultado Operacional utilizando do número 7 até o fim
    # índice 6 em diante
    resultado_operacional = margem_contribuicao + sum(valores[6:])
    
    # Faturamento considera apenas os dois primeiros itens
    faturamento = valores[0] + valores[1]
    
    # Cálculo percentual da rentabilidade
    rentabilidade = (resultado_operacional / faturamento) * 100

    # Exibe os indicadores formatados
    print(f"Receita Líquida: R$ {receita_liquida:,.2f}")
    print(f"Margem de Contribuição: R$ {margem_contribuicao:,.2f}")
    print(f"Resultado Operacional: R$ {resultado_operacional:,.2f}")
    print(f"Rentabilidade: {rentabilidade:,.1f}%")


def mostrar_lista_contas(df):
    """Mostra a listagem na tela."""
    
    print("\n--- LISTA DE CONTAS PROCESSADAS ---")
    
    # iterrows() percorre linha por linha do DataFrame
    for _, linha in df.iterrows():
        
        # Exibe os dados formatados de cada conta
        print(f"Item: {linha['Conta Contábil']} | Classe: {linha['Classificação']} | Valor: R$ {linha['Valor']:,.2f}")


def menu():
    
    while True:
        
        # Exibição do menu principal
        print("\n--- MENU PRINCIPAL ---")
        print("1. Mostrar Classificação e Valores")
        print("2. Calcular Indicadores Financeiros")
        print("3. Sair")

        # Recebe a opção digitada pelo usuário
        opcao = input("\nEscolha uma opção: ")

        # Opção 1: mostra a lista classificada
        if opcao == "1":
            dados = carregar_e_classificar_dados()
            mostrar_lista_contas(dados)
            
        # Opção 2: calcula os indicadores financeiros
        elif opcao == "2":
            dados = carregar_e_classificar_dados()
            calcular_e_mostrar_indicadores(dados)
            
        # Opção 3: encerra o programa
        elif opcao == "3":
            print("Encerrando o programa...")
            break
            
        # Caso o usuário digite algo inválido
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    menu()