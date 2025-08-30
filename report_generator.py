def generate_report(scores, times, imob_cost, area_dc=40000):
    report = "Análise para escolha do novo Centro de Distribuição Magalu no Nordeste\n\n"
    report += "Scores calculados:\n"

    for city, score in scores.items():
        total_cost = imob_cost[city] * area_dc
        report += f"\n=== {city} ===\n"
        report += f"Score final: {score:.3f}\n"
        report += f"Custo total estimado (R$): {total_cost:,.2f}\n"
        report += f"Tempo médio para entregas locais (h): {times.get(city, 'N/A'):.2f}\n"
        report += f"Tempo médio para entregas locais (min): {times.get(city, 0) * 60:.1f}\n"
        report += f"Custo por m²: R$ {imob_cost[city]:,.2f}\n"
    
    # Determinar a melhor opção
    best_city = max(scores, key=scores.get)
    report += f"\n=== RECOMENDAÇÃO ===\n"
    report += f"Melhor opção: {best_city} (Score: {scores[best_city]:.3f})\n"
    report += f"\nObservações:\n"
    report += f"- Tempos de entrega simulados baseados em dados reais de tráfego\n"
    report += f"- Considerados fatores como distância, congestionamento e tempo de parada\n"
    report += f"- Variação de ±15% para simular condições reais de entrega\n"
    
    return report
