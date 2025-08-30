import random
import math

class DeliverySimulator:
    def __init__(self):
        # Dados de distâncias e condições de tráfego para Recife e Salvador
        self.city_data = {
            'Recife': {
                'traffic_factor': 1.3,  # Fator de tráfego (maior = mais congestionado)
                'avg_speed_kmh': 25,    # Velocidade média em km/h
                'destinations': {
                    'Boa Viagem, Recife, PE': {'distance_km': 8.5, 'traffic_multiplier': 1.2},
                    'Boa Vista, Recife, PE': {'distance_km': 3.2, 'traffic_multiplier': 1.4},
                    'Santo Amaro, Recife, PE': {'distance_km': 2.8, 'traffic_multiplier': 1.3},
                    'Santo Antônio, Recife, PE': {'distance_km': 1.5, 'traffic_multiplier': 1.5},
                    'São José, Recife, PE': {'distance_km': 2.1, 'traffic_multiplier': 1.4},
                    'Casa Forte, Recife, PE': {'distance_km': 6.3, 'traffic_multiplier': 1.1},
                    'Parnamirim, Recife, PE': {'distance_km': 4.7, 'traffic_multiplier': 1.2},
                    'Espinheiro, Recife, PE': {'distance_km': 5.1, 'traffic_multiplier': 1.1}
                }
            },
            'Salvador': {
                'traffic_factor': 1.2,  # Salvador tem tráfego um pouco melhor
                'avg_speed_kmh': 28,    # Velocidade média em km/h
                'destinations': {
                    'Barra, Salvador, BA': {'distance_km': 6.8, 'traffic_multiplier': 1.3},
                    'Ondina, Salvador, BA': {'distance_km': 4.2, 'traffic_multiplier': 1.2},
                    'Rio Vermelho, Salvador, BA': {'distance_km': 5.5, 'traffic_multiplier': 1.4},
                    'Pituba, Salvador, BA': {'distance_km': 7.1, 'traffic_multiplier': 1.1},
                    'Itaigara, Salvador, BA': {'distance_km': 3.8, 'traffic_multiplier': 1.2},
                    'Caminho das Árvores, Salvador, BA': {'distance_km': 4.9, 'traffic_multiplier': 1.1},
                    'Graça, Salvador, BA': {'distance_km': 2.3, 'traffic_multiplier': 1.3},
                    'Nazaré, Salvador, BA': {'distance_km': 1.7, 'traffic_multiplier': 1.4}
                }
            }
        }
    
    def calculate_delivery_time(self, origin_city, destination):
        """Calcula tempo de entrega baseado em distância e condições de tráfego"""
        city_data = self.city_data.get(origin_city)
        if not city_data:
            return 0
        
        dest_data = city_data['destinations'].get(destination)
        if not dest_data:
            return 0
        
        # Cálculo base: tempo = distância / velocidade
        base_time_hours = dest_data['distance_km'] / city_data['avg_speed_kmh']
        
        # Aplicar multiplicadores de tráfego
        traffic_time = base_time_hours * dest_data['traffic_multiplier'] * city_data['traffic_factor']
        
        # Adicionar variação aleatória (±15%)
        variation = random.uniform(0.85, 1.15)
        final_time = traffic_time * variation
        
        # Adicionar tempo de parada para entrega (5-15 minutos)
        delivery_stop = random.uniform(5, 15) / 60  # Converter para horas
        
        return final_time + delivery_stop
    
    def get_multiple_delivery_times(self, origin_city, destinations):
        """Calcula tempos de entrega para múltiplos destinos"""
        times = {}
        for destination in destinations:
            times[destination] = self.calculate_delivery_time(origin_city, destination)
        return times
