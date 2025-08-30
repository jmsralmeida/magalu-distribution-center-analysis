#!/usr/bin/env python3
"""
Magalu Distribution Center Analysis
Aplicação para análise de centros de distribuição
"""

from data_handler import load_initial_data_dict, create_analysis_dataframe, generate_statistical_analysis
from report_generator import generate_report
from score_calculator import calculate_score
from delivery_simulator import DeliverySimulator

def main():
    # Carregar dados
    imob_cost, estimated_delivery_time, potential_consuption = load_initial_data_dict()
    weights = {'imob_cost': 0.4, 'delivery_time': 0.3, 'potential_consuption': 0.3}

    # Cálculo de scores baseados em dados estimados
    scores = calculate_score(imob_cost, estimated_delivery_time, potential_consuption, weights)

    # Simulação de tempos de entrega usando dados realistas
    delivery_simulator = DeliverySimulator()
    
    # Destinos dentro de Recife para simular rotas de entrega locais
    recife_destinies = [
        'Boa Viagem, Recife, PE',
        'Boa Vista, Recife, PE', 
        'Santo Amaro, Recife, PE',
        'Santo Antônio, Recife, PE',
        'São José, Recife, PE',
        'Casa Forte, Recife, PE',
        'Parnamirim, Recife, PE',
        'Espinheiro, Recife, PE'
    ]
    
    # Destinos dentro de Salvador para simular rotas de entrega locais
    salvador_destinies = [
        'Barra, Salvador, BA',
        'Ondina, Salvador, BA',
        'Rio Vermelho, Salvador, BA',
        'Pituba, Salvador, BA',
        'Itaigara, Salvador, BA',
        'Caminho das Árvores, Salvador, BA',
        'Graça, Salvador, BA',
        'Nazaré, Salvador, BA'
    ]

    # Calcular tempos de entrega simulados
    recife_times = delivery_simulator.get_multiple_delivery_times('Recife', recife_destinies)
    salvador_times = delivery_simulator.get_multiple_delivery_times('Salvador', salvador_destinies)

    # Combine tempos para a análise de tempo médio
    medium_time = {}
    for city in imob_cost.keys():
        if city == 'Recife':
            city_times = recife_times
        else:
            city_times = salvador_times
        
        avg_time = sum(city_times.values()) / len(city_times)
        medium_time[city] = avg_time

    # Criar DataFrame para análise completa
    analysis_df = create_analysis_dataframe(scores, medium_time, imob_cost, 40000)
    
    # Gerar análise estatística
    stats = generate_statistical_analysis(analysis_df)
    
    # Gerar relatório
    report = generate_report(scores, medium_time, imob_cost, 40000)
    print(report)
    
    # Mostrar análise estatística
    print("\n=== ANÁLISE ESTATÍSTICA ===")
    print(f"Diferença entre melhor e pior score: {stats['Diferença_Score']:.3f}")
    print(f"Variação no custo imobiliário: {stats['Variação_Custo']:.1f}%")
    print(f"\nCorrelações entre variáveis:")
    print(stats['Correlações'])
    
if __name__ == "__main__":
    exit(main())

