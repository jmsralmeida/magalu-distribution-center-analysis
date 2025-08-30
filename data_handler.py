import pandas as pd
import numpy as np

def normalize_data(data_dict, inverse=False):
    """Normaliza dados usando pandas para melhor performance"""
    df = pd.Series(data_dict)
    min_val, max_val = df.min(), df.max()
    
    if max_val == min_val:
        return {k: 1.0 for k in data_dict.keys()}
    
    if inverse:
        normalized = (max_val - df) / (max_val - min_val)
    else:
        normalized = (df - min_val) / (max_val - min_val)
    
    return normalized.to_dict()

def load_initial_data():
    """Carrega dados iniciais e retorna como DataFrame para análise"""
    data = {
        'Cidade': ['Recife', 'Salvador'],
        'Custo_Imobiliario': [8293, 7116],
        'Tempo_Entrega_Estimado': [1.5, 2.0],
        'Potencial_Consumo': [80, 90]
    }
    
    df = pd.DataFrame(data)
    return df

def create_analysis_dataframe(scores, times, imob_cost, area_dc=40000):
    """Cria DataFrame completo para análise"""
    data = {
        'Cidade': list(scores.keys()),
        'Score_Final': list(scores.values()),
        'Tempo_Entrega_Real': [times.get(city, 0) for city in scores.keys()],
        'Custo_Imobiliario_m2': [imob_cost[city] for city in scores.keys()],
        'Custo_Total_Estimado': [imob_cost[city] * area_dc for city in scores.keys()],
        'Area_DC_m2': [area_dc] * len(scores)
    }
    
    df = pd.DataFrame(data)
    
    # Adicionar métricas calculadas
    df['Tempo_Entrega_Minutos'] = df['Tempo_Entrega_Real'] * 60
    df['Custo_por_Hora_Entrega'] = df['Custo_Total_Estimado'] / df['Tempo_Entrega_Real']
    df['Ranking_Score'] = df['Score_Final'].rank(ascending=False)
    
    return df

def generate_statistical_analysis(df):
    """Gera análise estatística dos dados"""
    analysis = {
        'Estatísticas Gerais': df.describe(),
        'Correlações': df[['Score_Final', 'Tempo_Entrega_Real', 'Custo_Imobiliario_m2']].corr(),
        'Melhor_Opção': df.loc[df['Score_Final'].idxmax()],
        'Pior_Opção': df.loc[df['Score_Final'].idxmin()],
        'Diferença_Score': df['Score_Final'].max() - df['Score_Final'].min(),
        'Variação_Custo': df['Custo_Imobiliario_m2'].std() / df['Custo_Imobiliario_m2'].mean() * 100
    }
    return analysis

def load_initial_data_dict():
    """Mantém compatibilidade com código existente"""
    imob_cost = {'Recife': 8293, 'Salvador': 7116}
    delivery_time = {'Recife': 1.5, 'Salvador': 2.0}
    potential_consuption = {'Recife': 80, 'Salvador': 90}
    return imob_cost, delivery_time, potential_consuption