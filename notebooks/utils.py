"""Utility functions for data loading and exploration."""

import pandas as pd


def missing_data_summary(df):
    total_missing = df.isnull().sum()
    print(total_missing)
    percent_missing = (total_missing / len(df)) * 100
    summary = pd.DataFrame({
        'Dados Faltantes': total_missing,
        'Porcentagem (%)': percent_missing.round(2)
    })
    summary = summary[summary['Dados Faltantes'] > 0].sort_values(by='Porcentagem (%)', ascending=False)
    return summary


def filtrar_colunas_com_poucos_nans(df, limite_percentual=20):
    percentuais = (df.isnull().sum() / len(df)) * 100
    colunas_filtradas = percentuais[percentuais < limite_percentual].index
    return df[colunas_filtradas]


def carregar_excel(caminho, aba=0):
    """
    Carrega uma aba de um arquivo Excel, trata erros e padroniza os nomes das colunas.

    Parâmetros:
        caminho (str): Caminho absoluto ou relativo do arquivo Excel.
        aba (str ou int): Nome ou índice da aba.

    Retorna:
        DataFrame ou None.
    """
    if not os.path.exists(caminho):
        print(f"❌ Arquivo não encontrado: {caminho}")
        return None

    try:
        df = pd.read_excel(caminho, sheet_name=aba)
        print("✅ Arquivo carregado com sucesso!")

        # --- NOVA ETAPA: PADRONIZAÇÃO DOS NOMES DAS COLUNAS ---
        # 1. Remove espaços em branco do início e do fim.
        # 2. Substitui múltiplos espaços por um único espaço.
        # 3. Garante que todos os nomes das colunas sejam padronizados.
        df.columns = df.columns.str.strip().str.replace(r'\s+', ' ', regex=True)
        print("✅ Nomes das colunas padronizados.")
        # --- FIM DA NOVA ETAPA ---

        return df
    except PermissionError:
        print("❌ Permissão negada: feche o arquivo se ele estiver aberto.")
        return None
    except Exception as e:
        print(f"❌ Erro ao carregar o Excel: {e}")
        return None


def resumo_categorias(df):
    """
    Identifica colunas categóricas e imprime o nome da coluna,
    categorias existentes, quantidade absoluta e relativa de cada uma.
    """
    colunas_categoricas = df.select_dtypes(include=['object', 'category']).columns

    for coluna in colunas_categoricas:
        print(f"\n📌 Coluna: '{coluna}'")
        print("-" * 60)

        frequencia_absoluta = df[coluna].value_counts(dropna=False)
        frequencia_relativa = df[coluna].value_counts(normalize=True, dropna=False) * 100

        resumo = pd.DataFrame({
            'Categoria': frequencia_absoluta.index,
            'Frequência': frequencia_absoluta.values,
            'Porcentagem (%)': frequencia_relativa.values.round(2)
        })

        display(resumo)
