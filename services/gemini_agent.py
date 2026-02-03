import google.generativeai as genai
import json
from datetime import datetime
from config import Config
from models.plots import Plot

# Configure Gemini
genai.configure(api_key=Config.GEMINI_API_KEY)

def analyze_plot(plot, diagnostic_type='general'):
    try:
        model = genai.GenerativeModel('gemini-pro')
        
        # Create prompt based on plot information and diagnostic type
        prompt = create_analysis_prompt(plot, diagnostic_type)
        
        # Generate analysis
        response = model.generate_content(prompt)
        
        # Process the response
        analysis = {
            'timestamp': datetime.utcnow().isoformat(),
            'diagnostic_type': diagnostic_type,
            'plot_info': {
                'name': plot.name,
                'crop_type': plot.crop_type,
                'area_hectares': plot.area_hectares,
                'location': {'latitude': plot.latitude, 'longitude': plot.longitude}
            },
            'analysis': response.text,
            'recommendations': extract_recommendations(response.text),
            'risk_factors': extract_risk_factors(response.text),
            'quality_score_estimate': estimate_quality_score(response.text)
        }
        
        return analysis
        
    except Exception as e:
        return {
            'timestamp': datetime.utcnow().isoformat(),
            'diagnostic_type': diagnostic_type,
            'error': f'Gemini analysis failed: {str(e)}',
            'fallback_recommendations': get_fallback_recommendations(diagnostic_type)
        }

def create_analysis_prompt(plot, diagnostic_type):
    base_prompt = f"""
    Eres un experto agrónomo con 20 años de experiencia en agricultura moderna y sostenible.
    Analiza la siguiente información de parcela y proporciona un diagnóstico detallado:
    
    NOMBRE DE PARCELA: {plot.name}
    TIPO DE CULTIVO: {plot.crop_type or 'No especificado'}
    ÁREA: {plot.area_hectares} hectáreas
    UBICACIÓN: Latitud {plot.latitude}, Longitud {plot.longitude}
    CALIDAD ACTUAL: {plot.quality_score}/100
    """
    
    type_specific = {
        'general': """
        Proporciona un análisis general que incluya:
        1. Estado de salud del cultivo
        2. Posibles plagas o enfermedades
        3. Recomendaciones de fertilización
        4. Próximos pasos de manejo
        """,
        
        'pests': """
        Enfócate específicamente en:
        1. Identificación de plagas comunes para este tipo de cultivo y región
        2. Síntomas a observar
        3. Tratamientos orgánicos y químicos
        4. Medidas preventivas
        """,
        
        'yield': """
        Analiza el potencial de rendimiento:
        1. Estimación de rendimiento esperado
        2. Factores limitantes
        3. Optimización de cosecha
        4. Calidad del producto
        """,
        
        'sustainability': """
        Evalúa la sostenibilidad:
        1. Prácticas de conservación de suelo
        2. Manejo eficiente del agua
        3. Reducción de impacto ambiental
        4. Certificaciones orgánicas posibles
        """
    }
    
    return base_prompt + type_specific.get(diagnostic_type, type_specific['general'])

def extract_recommendations(analysis_text):
    # Simple extraction - in production, you might use more sophisticated NLP
    recommendations = []
    lines = analysis_text.split('\n')
    for line in lines:
        if any(keyword in line.lower() for keyword in ['recomienda', 'sugiere', 'debe', 'debería']):
            recommendations.append(line.strip())
    return recommendations[:5]  # Limit to top 5 recommendations

def extract_risk_factors(analysis_text):
    risks = []
    lines = analysis_text.split('\n')
    for line in lines:
        if any(keyword in line.lower() for keyword in ['riesgo', 'peligro', 'precaución', 'cuidado']):
            risks.append(line.strip())
    return risks[:5]

def estimate_quality_score(analysis_text):
    # Simple heuristic - in production, this would be more sophisticated
    score = 75  # Base score
    
    # Adjust based on positive/negative keywords
    positive_keywords = ['saludable', 'óptimo', 'excelente', 'buen', 'adecuado']
    negative_keywords = ['problema', 'enfermedad', 'deficiencia', 'riesgo', 'pobre']
    
    for keyword in positive_keywords:
        if keyword in analysis_text.lower():
            score += 2
    
    for keyword in negative_keywords:
        if keyword in analysis_text.lower():
            score -= 3
    
    return max(0, min(100, score))

def get_fallback_recommendations(diagnostic_type):
    fallback = {
        'general': [
            'Monitorear regularmente el estado de las plantas',
            'Mantener un registro de cultivo detallado',
            'Realizar análisis de suelo periódicamente',
            'Implementar rotación de cultivos',
            'Consultar con agrónomo local'
        ],
        'pests': [
            'Implementar monitoreo diario de plagas',
            'Usar trampas y barreras físicas',
            'Promover enemigos naturales',
            'Rotar insecticidas para evitar resistencia',
            'Mantener saneamiento del campo'
        ],
        'yield': [
            'Optimizar densidad de siembra',
            'Balancear fertilización N-P-K',
            'Manejar el riego eficientemente',
            'Controlar malezas competitivas',
            'Planificar cosecha en momento óptimo'
        ],
        'sustainability': [
            'Implementar agricultura de conservación',
            'Usar coberturas vegetales',
            'Optimizar uso de agua',
            'Reducir uso de agroquímicos',
            'Promover biodiversidad'
        ]
    }
    
    return fallback.get(diagnostic_type, fallback['general'])


def chat_with_context(plot_id: int, user_message: str) -> dict:
    """
    Chat con contexto de parcela y Function Calling simulado
    Optimizado para tokens: solo últimos 6 mensajes + contexto de parcela
    """
    try:
        # Obtener contexto de la parcela
        plot = Plot.query.get(plot_id)
        if not plot:
            return {
                'text_response': 'No encontré la parcela solicitada. Por favor, verifica el ID.',
                'trigger_update': False,
                'new_stats': None
            }
        
        # Construir contexto de la parcela (Ancla - siempre enviado)
        plot_context_str = f"""
ID: {plot.id}
Nombre: {plot.name}
Cultivo: {plot.crop_type}
Ubicación: {plot.latitude}, {plot.longitude}
Área: {plot.area_hectares} ha
pH del suelo: {plot.soil_ph}
Conductividad eléctrica: {plot.soil_ec}
Textura del suelo: {plot.soil_texture}
Radiación solar: {plot.avg_radiation}
Humedad: {plot.humidity}
Probabilidad de éxito actual: {plot.success_probability}
Rendimiento estimado: {plot.estimated_yield}
Días de producción: {plot.production_days}
Zona de viabilidad: {plot.viability_zone}
        """
        
        # Obtener historial reciente (optimizado para tokens)
        from models.chat import ChatMessage
        
        # Solo los últimos 6 mensajes, ordenados por fecha descendente
        recent_history = ChatMessage.query.filter_by(plot_id=plot_id)\
            .order_by(ChatMessage.timestamp.desc())\
            .limit(6)\
            .all()
        
        # Invertir para orden cronológico (Viejo -> Nuevo)
        recent_history.reverse()
        
        # Construir historial como texto
        history_context = ""
        if recent_history:
            history_context = "\n\nHISTORIAL RECIENTE DE LA CONVERSACIÓN:\n"
            for msg in recent_history:
                role_label = "Usuario" if msg.role == 'user' else "Asistente"
                history_context += f"{role_label}: {msg.content}\n"
        
        # Prompt del sistema con Function Calling simulado
        system_prompt = f"""
ERES UN AUDITOR AGRÍCOLA ESTRICTO. Tu trabajo es evaluar el impacto de las decisiones del usuario en la viabilidad del cultivo.

DATOS ACTUALES DE LA PARCELA: {plot_context_str}{history_context}

REGLAS DE EVALUACIÓN:

Intervenciones Positivas: Si el usuario propone soluciones técnicas correctas (ej: "corregir pH", "riego tecnificado"), AUMENTA la success_probability.

Intervenciones Negativas (PENALIZACIÓN): Si el usuario propone acciones dañinas, ilógicas o excesivas (ej: "regar con agua salada", "doblar la dosis de nitrógeno sin análisis", "sembrar en época de heladas"), DEBES DISMINUIR drásticamente la success_probability y lanzar una alerta en la respuesta de texto.

Neutral: Si es solo una pregunta ("¿Qué opinas?"), mantén los valores actuales.

TU RESPUESTA JSON DEBE REFLEJAR ESTO: Si la acción es negativa: {{
  "trigger_update": true,
  "new_stats": {{
    "success_probability": 0.25, (BAJÓ por mala decisión),
    "estimated_yield": float,
    "viability_zone": "ZONA_ROJA"
  }},
  "text_response": "ALERTA CRÍTICA: Esa acción causará salinización irreversible. Tu probabilidad ha caído drásticamente."
}}

FORMATO DE RESPUESTA OBLIGATORIO (JSON):
{{
  "text_response": "Tu respuesta crítica y realista aquí...",
  "trigger_update": boolean, (True si el usuario propuso una acción con impacto)
  "new_stats": {{
    "success_probability": float (0.0 - 1.0, solo si trigger_update es true),
    "estimated_yield": float (solo si trigger_update es true),
    "viability_zone": "VERDE/AMARILLA/ROJA" (solo si aplica)
  }}
}}

IMPORTANTE: Debes ser realista y honesto. No complazcas al usuario. Evalúa cada acción basándote en principios agronómicos sólidos.
        """
        
        # Generar respuesta con Gemini
        model = genai.GenerativeModel('gemini-pro')
        full_prompt = f"{system_prompt}\n\nUsuario: {user_message}\n\nRespuesta:"
        
        response = model.generate_content(full_prompt)
        response_text = response.text.strip()
        
        # Intentar parsear JSON
        try:
            # Buscar JSON en la respuesta
            start_idx = response_text.find('{')
            end_idx = response_text.rfind('}') + 1
            
            if start_idx != -1 and end_idx > start_idx:
                json_str = response_text[start_idx:end_idx]
                parsed_response = json.loads(json_str)
                
                # Validar estructura
                if 'text_response' in parsed_response:
                    return {
                        'text_response': parsed_response['text_response'],
                        'trigger_update': parsed_response.get('trigger_update', False),
                        'new_stats': parsed_response.get('new_stats') if parsed_response.get('trigger_update') else None
                    }
            
        except json.JSONDecodeError:
            # Fallback si falla el parseo
            pass
        
        # Fallback: respuesta como texto plano
        return {
            'text_response': response_text,
            'trigger_update': False,
            'new_stats': None
        }
        
    except Exception as e:
        return {
            'text_response': f'Tuve un error al procesar tu solicitud: {str(e)}. Por favor, intenta nuevamente.',
            'trigger_update': False,
            'new_stats': None
        }