# Documentación - Dashboard Routes
## routes/dashboard.py

**URL Base:** `http://localhost:5000/api`  
**Autenticación:** Se requiere token Bearer (JWT de Clerk) para todas las rutas  
**Modo Simulación:** En desarrollo (`FLASK_ENV=development`), se usa ID de prueba `user_2test_harvest_2026` si no se proporciona token

---

## Endpoints de Gestión de Parcelas

### GET /plots
**Descripción:** Obtiene la lista de todas las parcelas del usuario autenticado.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):** No aplica

**Respuesta Exitosa (200):**
```json
[
  {
    "id": 1,
    "owner_id": "user_123",
    "name": "Parcela Norte",
    "description": "Terreno de cultivo principal",
    "latitude": 40.7128,
    "longitude": -74.0060,
    "area_hectares": 5.5,
    "crop_type": "maiz",
    "is_public": false,
    "quality_score": 75,
    "soil_ph": 6.5,
    "soil_ec": 1.2,
    "soil_texture": "franco",
    "avg_radiation": 18.5,
    "humidity": 65.0,
    "success_probability": 0.75,
    "estimated_yield": 12.5,
    "production_days": 120,
    "viability_zone": "VERDE",
    "created_at": "2026-02-02T12:00:00",
    "updated_at": "2026-02-02T16:20:00"
  }
]
```

**Posibles Errores:**
- `500` - Error interno del servidor

---

### POST /plots
**Descripción:** Registra una nueva parcela (Soil Handshake). Aplica validación de unicidad (Nombre/GPS) y límite de cuota (Máx 5).

**Auth:** Requerido (Bearer Token)

**Body:**
```json
{
  "name": "string (obligatorio)",
  "description": "string (opcional)",
  "latitude": "number (obligatorio)",
  "longitude": "number (obligatorio)",
  "area_hectares": "number (obligatorio)",
  "crop_type": "string (opcional)",
  "is_public": "boolean (opcional, default: false)",
  "soil_texture": "string (opcional, default: 'Franco')"
}
```

**Respuestas:**

* **201 Created:**
    ```json
    {
      "success": true,
      "message": "Parcela registrada correctamente",
      "data": {
        "id": 2,
        "owner_id": "user_123",
        "name": "Nueva Parcela",
        "description": "Descripción de la parcela",
        "latitude": 40.7580,
        "longitude": -73.9855,
        "area_hectares": 3.2,
        "crop_type": "tomate",
        "is_public": false,
        "quality_score": 0,
        "soil_ph": 6.5,
        "soil_ec": 1.2,
        "soil_texture": "Franco",
        "avg_radiation": 18.5,
        "humidity": 65.0,
        "success_probability": null,
        "estimated_yield": null,
        "production_days": null,
        "viability_zone": null,
        "created_at": "2026-02-02T14:30:00",
        "updated_at": "2026-02-02T14:30:00"
      }
    }
    ```

* **403 Forbidden:** Límite de parcelas alcanzado.
    ```json
    {
      "success": false,
      "error_type": "QuotaExceeded",
      "message": "Límite de la versión Demo alcanzado (5 parcelas)."
    }
    ```

* **409 Conflict:** Nombre o ubicación duplicada.
    ```json
    {
      "success": false,
      "error_type": "Conflict",
      "message": "Ya existe una parcela con este nombre o en esta ubicación."
    }
    ```

* **400 Bad Request:** Faltan campos obligatorios.
    ```json
    {
      "success": false,
      "error_type": "ValidationError",
      "message": "Faltan campos obligatorios: name, latitude, longitude, area_hectares"
    }
    ```

* **500 Internal Server Error:** Error del sistema.
    ```json
    {
      "success": false,
      "error_type": "ServerError",
      "message": "Error interno del servidor al crear la parcela"
    }
    ```

---

### GET /plots/{plot_id}
**Descripción:** Obtiene los detalles de una parcela específica del usuario.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):** No aplica

**Respuesta Exitosa (200):**
```json
{
  "id": 1,
  "owner_id": "user_123",
  "name": "Parcela Norte",
  "description": "Terreno de cultivo principal",
  "latitude": 40.7128,
  "longitude": -74.0060,
  "area_hectares": 5.5,
  "crop_type": "maiz",
  "is_public": false,
  "quality_score": 75,
  "soil_ph": 6.5,
  "soil_ec": 1.2,
  "soil_texture": "franco",
  "avg_radiation": 18.5,
  "humidity": 65.0,
  "success_probability": 0.75,
  "estimated_yield": 12.5,
  "production_days": 120,
  "viability_zone": "VERDE",
  "created_at": "2026-02-02T12:00:00",
  "updated_at": "2026-02-02T16:20:00"
}
```

**Posibles Errores:**
- `404` - Parcela no encontrada
- `500` - Error interno del servidor

---

### PUT /plots/{plot_id}
**Descripción:** Actualiza los datos de una parcela específica.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):**
```json
{
  "name": "string (opcional)",
  "description": "string (opcional)",
  "latitude": "number (opcional)",
  "longitude": "number (opcional)",
  "area_hectares": "number (opcional)",
  "crop_type": "string (opcional)",
  "is_public": "boolean (opcional)",
  "quality_score": "integer (opcional)",
  "soil_ph": "number (opcional)",
  "soil_ec": "number (opcional)",
  "soil_texture": "string (opcional)",
  "avg_radiation": "number (opcional)",
  "humidity": "number (opcional)"
}
```

**Respuesta Exitosa (200):**
```json
{
  "id": 1,
  "owner_id": "user_123",
  "name": "Parcela Actualizada",
  "description": "Descripción actualizada",
  "latitude": 40.7128,
  "longitude": -74.0060,
  "area_hectares": 6.0,
  "crop_type": "maiz",
  "is_public": true,
  "quality_score": 80,
  "soil_ph": 6.8,
  "soil_ec": 1.1,
  "soil_texture": "arcilloso",
  "avg_radiation": 19.0,
  "humidity": 70.0,
  "success_probability": null,
  "estimated_yield": null,
  "production_days": null,
  "viability_zone": null,
  "created_at": "2026-02-02T12:00:00",
  "updated_at": "2026-02-02T15:45:00"
}
```

**Posibles Errores:**
- `400` - No se proporcionaron datos para actualizar
- `404` - Parcela no encontrada
- `500` - Error interno del servidor

---

### DELETE /plots/{plot_id}
**Descripción:** Elimina una parcela específica del sistema.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):** No aplica

**Respuesta Exitosa (200):**
```json
{
  "message": "Plot deleted successfully"
}
```

**Posibles Errores:**
- `404` - Parcela no encontrada
- `500` - Error interno del servidor

---

### POST /plots/{plot_id}/oracle
**Descripción:** Ejecuta simulación de viabilidad de cultivo usando el motor MarketOracle con Gemini AI.

**Auth:** Requerido (Bearer Token)

**Body (JSON Entrada):**
```json
{
  "crop_type": "string (opcional, usa el crop_type de la parcela si no se especifica)"
}
```

**Respuesta Exitosa (200):**
```json
{
  "plot_id": 1,
  "crop_type": "maiz",
  "simulation": {
    "success_probability": 0.75,
    "estimated_yield_ton": 12.5,
    "production_days": 120,
    "viability_zone": "VERDE",
    "risk_analysis": "El suelo y clima son óptimos para el cultivo de maíz. El pH de 6.8 está dentro del rango ideal y la conductividad eléctrica no presenta problemas de salinidad.",
    "surgical_recommendation": "Mantener las condiciones actuales del suelo y monitorear niveles de nitrógeno durante el ciclo de cultivo."
  },
  "updated_plot": {
    "id": 1,
    "owner_id": "user_123",
    "name": "Parcela Norte",
    "description": "Terreno de cultivo principal",
    "latitude": 40.7128,
    "longitude": -74.0060,
    "area_hectares": 5.5,
    "crop_type": "maiz",
    "is_public": false,
    "quality_score": 75,
    "soil_ph": 6.8,
    "soil_ec": 1.2,
    "soil_texture": "franco",
    "avg_radiation": 18.5,
    "humidity": 65.0,
    "success_probability": 0.75,
    "estimated_yield": 12.5,
    "production_days": 120,
    "viability_zone": "VERDE",
    "created_at": "2026-02-02T12:00:00",
    "updated_at": "2026-02-02T16:20:00"
  }
}
```

**Posibles Errores:**
- `400` - Se requiere crop_type para la simulación
- `404` - Parcela no encontrada
- `500` - Error en la simulación del MarketOracle

---

## Notas Adicionales

- **Límite de Cuota:** Versión demo limitada a 5 parcelas por usuario
- **Validación de Unicidad:** No se permiten nombres ni coordenadas duplicadas por usuario
- **MarketOracle:** Actualiza automáticamente los campos de viabilidad en la parcela
- **Formato de Fechas:** Todas las fechas siguen el formato ISO 8601
- **Respuesta Estándar:** Estructura consistente con `success`, `message`, `data` o `error_type`