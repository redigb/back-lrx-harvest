import requests
import json
import google.generativeai as genai
from datetime import datetime
from typing import Dict, List, Optional
from config import Config
from models.database import db
from models.plots import Plot
from models.crops import Crop

# Configure Gemini
genai.configure(api_key=Config.GEMINI_API_KEY)

def get_market_prices(crop_type: str = None, location: str = None) -> Dict:
    try:
        # This would integrate with real market APIs like:
        # - USDA AMS (Agricultural Marketing Service)
        # - Bloomberg Commodity Index
        # - Local market exchanges
        
        # Simulated market data for demonstration
        base_prices = {
            'maiz': {'price': 250.5, 'unit': 'tonelada', 'change': 2.3},
            'trigo': {'price': 320.8, 'unit': 'tonelada', 'change': -1.2},
            'soja': {'price': 420.2, 'unit': 'tonelada', 'change': 4.1},
            'arroz': {'price': 380.3, 'unit': 'tonelada', 'change': 0.8},
            'cafe': {'price': 2850.0, 'unit': 'saco', 'change': 3.5},
            'tomate': {'price': 2.5, 'unit': 'kg', 'change': -2.1},
            'papa': {'price': 1.8, 'unit': 'kg', 'change': 1.5}
        }
        
        crop_key = crop_type.lower() if crop_type else 'maiz'
        market_data = base_prices.get(crop_key, base_prices['maiz'])
        
        return {
            'crop': crop_type or 'maiz',
            'location': location or 'mercado nacional',
            'price': market_data['price'],
            'unit': market_data['unit'],
            'change_percentage': market_data['change'],
            'last_updated': datetime.utcnow().isoformat(),
            'market_trend': 'up' if market_data['change'] > 0 else 'down',
            'source': 'Mercado Agropecuario'
        }
        
    except Exception as e:
        return {
            'error': f'Failed to fetch market data: {str(e)}',
            'timestamp': datetime.utcnow().isoformat()
        }

def get_market_trends(crop_type: str = None, period_days: int = 30) -> Dict:
    try:
        # Simulated historical data
        import random
        
        trends = []
        base_price = 250.0
        
        for i in range(period_days):
            date = datetime.now().date()
            date = date.replace(day=date.day - period_days + i + 1)
            
            # Simulate price fluctuation
            variation = random.uniform(-5, 5)
            price = base_price + variation
            
            trends.append({
                'date': date.isoformat(),
                'price': round(price, 2),
                'volume': random.randint(100, 1000)
            })
        
        # Calculate statistics
        prices = [t['price'] for t in trends]
        avg_price = sum(prices) / len(prices)
        min_price = min(prices)
        max_price = max(prices)
        
        return {
            'crop': crop_type or 'general',
            'period_days': period_days,
            'trends': trends,
            'statistics': {
                'average_price': round(avg_price, 2),
                'min_price': round(min_price, 2),
                'max_price': round(max_price, 2),
                'volatility': round((max_price - min_price) / avg_price * 100, 2)
            },
            'recommendation': get_market_recommendation(avg_price, min_price, max_price)
        }
        
    except Exception as e:
        return {
            'error': f'Failed to generate market trends: {str(e)}',
            'timestamp': datetime.utcnow().isoformat()
        }

def get_market_recommendation(avg_price: float, min_price: float, max_price: float) -> str:
    volatility = (max_price - min_price) / avg_price * 100
    
    if volatility > 15:
        return "ALTA VOLATILIDAD - Considerar dividir ventas en varias fechas"
    elif volatility < 5:
        return "MERCADO ESTABLE - Buena oportunidad para planificar ventas"
    elif avg_price > (min_price + max_price) / 2:
        return "PRECIO ARRIBA DEL PROMEDIO - Momento favorable para ventas"
    else:
        return "PRECIO ABAJO DEL PROMEDIO - Considerar esperar si es posible"

def get_demand_forecast(crop_type: str, region: str = None) -> Dict:
    try:
        # Simulated demand forecast
        demand_levels = {
            'alto': 85,
            'medio': 60,
            'bajo': 35
        }
        
        # Simple heuristic based on crop type and season
        import calendar
        current_month = datetime.now().month
        
        seasonal_demand = {
            'maiz': {'spring': 'medio', 'summer': 'alto', 'fall': 'alto', 'winter': 'bajo'},
            'trigo': {'spring': 'alto', 'summer': 'bajo', 'fall': 'medio', 'winter': 'medio'},
            'soja': {'spring': 'bajo', 'summer': 'medio', 'fall': 'alto', 'winter': 'medio'}
        }
        
        # Determine season
        if current_month in [3, 4, 5]:
            season = 'spring'
        elif current_month in [6, 7, 8]:
            season = 'summer'
        elif current_month in [9, 10, 11]:
            season = 'fall'
        else:
            season = 'winter'
        
        crop_demands = seasonal_demand.get(crop_type.lower(), seasonal_demand['maiz'])
        demand_level = crop_demands.get(season, 'medio')
        
        return {
            'crop': crop_type,
            'region': region or 'nacional',
            'season': season,
            'demand_level': demand_level,
            'demand_score': demand_levels[demand_level],
            'forecast_period': f'Próximos 90 días',
            'key_factors': [
                f'Demanda estacional: {season}',
                f'Tendencia del mercado: {demand_level}',
                'Condiciones climáticas actuales',
                'Precios internacionales'
            ],
            'recommendations': get_demand_recommendations(demand_level)
        }
        
    except Exception as e:
        return {
            'error': f'Failed to generate demand forecast: {str(e)}',
            'timestamp': datetime.utcnow().isoformat()
        }

def get_demand_recommendations(demand_level: str) -> List[str]:
    recommendations = {
        'alto': [
            'Optimizar producción para maximizar rendimiento',
            'Considerar expansión del área cultivada',
            'Establecer contratos de venta anticipados',
            'Monitorear calidad para obtener mejores precios'
        ],
        'medio': [
            'Mantener producción estable',
            'Diversificar canales de venta',
            'Mejorar eficiencia de costos',
            'Explorar mercados especializados'
        ],
        'bajo': [
            'Foco en calidad sobre cantidad',
            'Almacenamiento para mejores precios futuros',
            'Búsqueda de mercados alternativos',
            'Reducción de costos de producción'
        ]
    }
    
    return recommendations.get(demand_level, recommendations['medio'])

def get_competitive_analysis(crop_type: str) -> Dict:
    try:
        # Simulated competitive landscape
        return {
            'crop': crop_type,
            'market_share': {
                'large_producers': 45,
                'medium_farms': 35,
                'small_farms': 20
            },
            'competitors': [
                {
                    'name': 'AgroIndustrias del Norte',
                    'market_position': 'Líder',
                    'strengths': ['Economías de escala', 'Tecnología avanzada', 'Cadenas de distribución'],
                    'estimated_production': '50,000 ton/año'
                },
                {
                    'name': 'Cooperativa Central',
                    'market_position': 'Fuerte',
                    'strengths': ['Red de asociados', 'Calidad certificada', 'Precios competitivos'],
                    'estimated_production': '30,000 ton/año'
                }
            ],
            'market_opportunities': [
                'Creciente demanda orgánica',
                'Exportaciones a mercados emergentes',
                'Productos con valor agregado',
                'Agricultura de precisión'
            ],
            'threats': [
                'Cambios climáticos',
                'Variaciones en precios internacionales',
                'Nuevas regulaciones ambientales',
                'Competencia importada'
            ]
        }
        
    except Exception as e:
        return {
            'error': f'Failed to generate competitive analysis: {str(e)}',
            'timestamp': datetime.utcnow().isoformat()
        }


class RegionalRecommender:
    @staticmethod
    def detect_zone(latitude: float, longitude: float) -> str:
        """
        Detecta la zona geográfica de Perú basado en coordenadas
        """
        try:
            # Lógica simple para detección de zona en Perú
            # Costa: longitud entre -81 y -75, latitud entre -18 y 0
            if longitude < -75 and latitude > -18 and latitude < 0:
                return 'COSTA'
            # Sierra: áreas de alta altitud (Andes)
            elif longitude >= -75 and longitude <= -70 and latitude > -18:
                return 'SIERRA'
            # Selva: Amazonía peruana
            elif longitude < -70 and latitude < -10:
                return 'SELVA'
            else:
                # Fallback usando Gemini para casos complejos
                model = genai.GenerativeModel('gemini-pro')
                prompt = f"Clasifica lat {latitude}, lon {longitude} en Perú como COSTA, SIERRA o SELVA. Responde solo una palabra"
                response = model.generate_content(prompt)
                zone = response.text.strip().upper()
                
                # Validar que la respuesta sea una zona válida
                if zone in ['COSTA', 'SIERRA', 'SELVA']:
                    return zone
                else:
                    return 'COSTA'  # Default
        except Exception:
            return 'COSTA'  # Default en caso de error
    
    @staticmethod
    def get_recommendations(plot_id: int) -> Dict:
        """
        Obtiene recomendaciones de cultivos para la zona de la parcela
        """
        try:
            # Obtener parcela
            plot = Plot.query.get(plot_id)
            if not plot:
                return {'error': f'Plot with ID {plot_id} not found'}
            
            # Detectar zona
            zone = RegionalRecommender.detect_zone(plot.latitude, plot.longitude)
            
            # Consultar cultivos existentes para la zona
            existing_crops = Crop.query.filter_by(recommended_zone=zone).all()
            
            # Lógica de cache: si hay menos de 2 cultivos, generar nuevos con Gemini
            if len(existing_crops) < 2:
                model = genai.GenerativeModel('gemini-pro')
                prompt = f"""
                Genera 5 cultivos rentables para la región {zone} de Perú.
                Responde SOLO en formato JSON con este esquema:
                [
                    {{
                        "name": "Nombre del cultivo",
                        "difficulty": "Fácil/Medio/Difícil",
                        "image_keyword": "palabra_en_ingles_para_imagen",
                        "base_yield_ton": 10.5
                    }}
                ]
                """
                
                response = model.generate_content(prompt)
                response_text = response.text
                
                # Extraer JSON
                start_idx = response_text.find('[')
                end_idx = response_text.rfind(']') + 1
                json_str = response_text[start_idx:end_idx]
                
                import json
                new_crops_data = json.loads(json_str)
                
                # Guardar nuevos cultivos en la BD (evitando duplicados)
                for crop_data in new_crops_data:
                    existing = Crop.query.filter_by(name=crop_data['name']).first()
                    if not existing:
                        new_crop = Crop(
                            name=crop_data['name'],
                            recommended_zone=zone,
                            difficulty=crop_data['difficulty'],
                            image_keyword=crop_data['image_keyword'],
                            base_yield_ton=crop_data['base_yield_ton']
                        )
                        db.session.add(new_crop)
                
                db.session.commit()
                
                # Recargar cultivos actualizados
                existing_crops = Crop.query.filter_by(recommended_zone=zone).all()
            
            return {
                'plot_id': plot_id,
                'detected_zone': zone,
                'location': {'latitude': plot.latitude, 'longitude': plot.longitude},
                'recommended_crops': [crop.to_dict() for crop in existing_crops],
                'total_crops': len(existing_crops)
            }
            
        except Exception as e:
            return {
                'error': f'Failed to get recommendations: {str(e)}',
                'fallback_crops': []
            }


class MarketOracle:
    @staticmethod
    def simulate_viability(plot_id: int, crop_type: str, technological_improvements: str = None) -> Dict:
        try:
            # Buscar la parcela por ID
            plot = Plot.query.get(plot_id)
            if not plot:
                return {'error': f'Plot with ID {plot_id} not found'}
            
            # Validar datos críticos - usar valores estándar si faltan
            if plot.soil_ph is None:
                plot.soil_ph = 6.5  # pH estándar para大多数 cultivos
            if plot.soil_ec is None:
                plot.soil_ec = 1.2  # Conductividad estándar
            if plot.soil_texture is None:
                plot.soil_texture = 'franco'
            if plot.avg_radiation is None:
                plot.avg_radiation = 18.5  # MJ/m²/día
            if plot.humidity is None:
                plot.humidity = 65.0  # Porcentaje
            
            # Crear modelo Gemini y generar análisis
            model = genai.GenerativeModel('gemini-pro')
            
            # Construir prompt exacto según especificación
            improvements_section = ""
            technology_field = ""
            
            if technological_improvements:
                improvements_section = f"\n- Mejoras Tecnológicas: {technological_improvements}"
                technology_field = ',\n  "technology_impact": "Descripción del impacto de las mejoras tecnológicas en la viabilidad"'
            
            prompt = f"""
ERES UN AUDITOR DE RIESGO AGRÍCOLA Y BIO-ESTADÍSTICO.
Tu misión es encontrar el "Pozo de Éxito" (Success Well). Debes cruzar los datos de la parcela con las necesidades biológicas del cultivo solicitado.

[DATOS DE ENTRADA]
- Cultivo Objetivo: {crop_type}
- Ubicación GPS: {plot.latitude}, {plot.longitude}
- Firma de Suelo: pH={plot.soil_ph}, Conductividad Eléctrica={plot.soil_ec}, Textura={plot.soil_texture}
- Clima Base: Radiación Solar={plot.avg_radiation}, Humedad={plot.humidity}{improvements_section}

[LÓGICA DE PROCESAMIENTO QUIRÚRGICO]
1. VALIDACIÓN DE RANGO: Si el pH o la Salinidad (EC) superan el umbral de tolerancia del {crop_type}, la probabilidad de éxito cae por debajo del 40% inmediatamente.
2. CÁLCULO DE PROBABILIDAD (0.0 - 1.0): Basado en la sinergia entre clima y suelo. Considera el impacto de las mejoras tecnológicas.
3. CICLO FENOLÓGICO: Estima los días exactos desde siembra a cosecha según la latitud y tecnologías aplicadas.
4. MAPA DE CALOR: Define si esta parcela es ZONA_VERDE (Alta seguridad), ZONA_AMARILLA (Riesgo manejable) o ZONA_ROJA (Pérdida inminente).

[SALIDA REQUERIDA - JSON PURO]
Devuelve SOLO un objeto JSON con estas claves exactas:
{{
  "success_probability": (float 0.0-1.0),
  "estimated_yield_ton": (float),
  "production_days": (int),
  "viability_zone": "VERDE/AMARILLA/ROJA",
  "risk_analysis": "Explicación técnica corta y directa sobre por qué fallaría o tendría éxito",
  "surgical_recommendation": "Acción correctiva específica (ej. corrección de pH)"{technology_field}
}}
"""
            
            # Generar contenido con Gemini
            response = model.generate_content(prompt)
            
            # Parsear JSON de respuesta
            try:
                # Extraer JSON del texto de respuesta
                response_text = response.text
                # Buscar el objeto JSON en la respuesta
                start_idx = response_text.find('{')
                end_idx = response_text.rfind('}') + 1
                json_str = response_text[start_idx:end_idx]
                
                result = json.loads(json_str)
            except json.JSONDecodeError as e:
                # Fallback si no se puede parsear el JSON
                result = {
                    'success_probability': 0.5,
                    'estimated_yield_ton': plot.area_hectares * 2.5,
                    'production_days': 120,
                    'viability_zone': 'AMARILLA',
                    'risk_analysis': 'Error parsing AI response - using defaults',
                    'surgical_recommendation': 'Verify soil conditions and try again'
                }
            
            # Actualizar la parcela con los resultados
            plot.success_probability = result.get('success_probability')
            plot.estimated_yield = result.get('estimated_yield_ton')
            plot.production_days = result.get('production_days')
            plot.viability_zone = result.get('viability_zone')
            
            # Hacer commit a la base de datos
            db.session.commit()
            
            # Retornar el resultado
            return result
            
        except Exception as e:
            db.session.rollback()
            return {
                'error': f'MarketOracle simulation failed: {str(e)}',
                'fallback_data': {
                    'success_probability': 0.3,
                    'estimated_yield_ton': 0,
                    'production_days': 0,
                    'viability_zone': 'ROJA',
                    'risk_analysis': f'System error: {str(e)}',
                    'surgical_recommendation': 'Check system configuration and retry'
                }
            }