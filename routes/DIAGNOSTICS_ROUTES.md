# Documentación - Diagnostics Routes
## routes/diagnostics.py

**URL Base:** `http://localhost:5000/api`  
**Autenticación:** Se requiere token Bearer (JWT de Clerk) para todas las rutas  
**Integración:** Usa servicios de Gemini AI para análisis agrícola y datos meteorológicos simulados

---

## Endpoints de Diagnóstico Agrícola

### POST /diagnostics/plot/{plot_id}
**Descripción:** Realiza un diagnóstico agrícola de la parcela usando análisis de Gemini AI.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):**
```json
{
  "type": "string (opcional, valores: 'general', 'pests', 'yield', 'sustainability', default: 'general')"
}
```

**Respuesta Exitosa (200):**
```json
{
  "plot_id": 1,
  "diagnostic_type": "general",
  "analysis": {
    "timestamp": "2026-02-02T16:30:00",
    "diagnostic_type": "general",
    "plot_info": {
      "name": "Parcela Norte",
      "crop_type": "maiz",
      "area_hectares": 5.5,
      "location": {"latitude": 40.7128, "longitude": -74.0060}
    },
    "analysis": "El cultivo presenta condiciones saludables con buen desarrollo vegetativo. Se observa adecuado equilibrio nutricional y ausencia de síntomas visibles de estrés hídrico.",
    "recommendations": [
      "Monitorear regularmente el estado de las plantas",
      "Mantener un registro de cultivo detallado",
      "Realizar análisis de suelo periódicamente",
      "Implementar rotación de cultivos",
      "Consultar con agrónomo local"
    ],
    "risk_factors": [
      "Posible incidencia de plagas en temporada de lluvias",
      "Variabilidad climática puede afectar el rendimiento"
    ],
    "quality_score_estimate": 75
  },
  "timestamp": "2026-02-02T16:30:00"
}
```

**Posibles Errores:**
- `404` - Parcela no encontrada
- `500` - Error en el análisis de Gemini

---

### GET /diagnostics/plot/{plot_id}/history
**Descripción:** Obtiene el historial de diagnósticos de una parcela específica.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):** No aplica

**Respuesta Exitosa (200):**
```json
{
  "plot_id": 1,
  "diagnostics": [],
  "message": "Diagnostics history feature coming soon"
}
```

**Posibles Errores:**
- `404` - Parcela no encontrada
- `500` - Error interno del servidor

---

### GET /diagnostics/weather/{plot_id}
**Descripción:** Obtiene información meteorológica actual y pronóstico para la ubicación de la parcela.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):** No aplica

**Respuesta Exitosa (200):**
```json
{
  "plot_id": 1,
  "location": {"latitude": 40.7128, "longitude": -74.0060},
  "weather": {
    "temperature": 25.5,
    "humidity": 65,
    "rainfall": 2.3,
    "conditions": "partly_cloudy"
  },
  "forecast": [
    {"day": "tomorrow", "temp_high": 28, "temp_low": 18, "rain_chance": 20},
    {"day": "day_after", "temp_high": 26, "temp_low": 17, "rain_chance": 40}
  ]
}
```

**Posibles Errores:**
- `404` - Parcela no encontrada
- `500` - Error interno del servidor

---

## Tipos de Diagnóstico Disponibles

### `general`
Análisis completo del estado de salud del cultivo que incluye:
- Estado general de salud del cultivo
- Posibles plagas o enfermedades detectadas
- Recomendaciones de fertilización
- Próximos pasos de manejo

### `pests`
Enfoque específico en manejo integrado de plagas:
- Identificación de plagas comunes para el tipo de cultivo y región
- Síntomas a observar
- Tratamientos orgánicos y químicos recomendados
- Medidas preventivas

### `yield`
Análisis orientado a optimización de rendimiento:
- Estimación de rendimiento esperado
- Factores limitantes identificados
- Optimización de cosecha
- Calidad del producto esperada

### `sustainability`
Evaluación de prácticas sostenibles:
- Prácticas de conservación de suelo
- Manejo eficiente del agua
- Reducción de impacto ambiental
- Posibilidad de certificaciones orgánicas

---

## Notas Técnicas

- **Fuente de Datos:** Usa simulación de datos meteorológicos (implementación futura con API real)
- **Integración Gemini:** Los diagnósticos se generan usando modelos de lenguaje de Google Gemini
- **Historial:** Funcionalidad pendiente de implementación con tabla dedicada
- **Formato de Fechas:** Todas las fechas siguen el formato ISO 8601
- **Respuestas:** Estructura JSON consistente con datos de análisis y metadatos

---

## Próximas Mejoras

- Integración con APIs meteorológicas reales
- Almacenamiento permanente de historial de diagnósticos
- Comparación temporal de análisis
- Alertas automáticas basadas en resultados