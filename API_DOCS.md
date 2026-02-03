# Documentación API - LRX Harvest Backend
## 📚 Navegación de Documentación

> **Nota Importante:** Esta documentación ha sido reorganizada para mayor claridad. Para documentación detallada y actualizada, consulta los siguientes archivos específicos:

---

## 🎯 Documentación por Módulo

### 📊 [Dashboard Routes](./routes/DASHBOARD_ROUTES.md)
**Gestión completa de parcelas y simulación MarketOracle**
- CRUD de parcelas (GET, POST, PUT, DELETE)
- Simulación de viabilidad con MarketOracle
- Validaciones de negocio (cuota, unicidad)
- Respuestas estandarizadas

### 🩺 [Diagnostics Routes](./routes/DIAGNOSTICS_ROUTES.md)
**Análisis agrícola con Gemini AI y meteorología**
- Diagnósticos especializados (general, plagas, rendimiento, sostenibilidad)
- Datos meteorológicos y pronósticos
- Historial de análisis (feature coming soon)

---

## 🏠 [Índice Principal](./INDEX.md)
**Portal central de toda la documentación**
- Guía rápida de endpoints
- Arquitectura del sistema
- Configuración y notas técnicas
- Estructura de respuestas estándar

---

## ⚡ Referencia Rápida

### Configuración Básica
```bash
# URL Base
http://localhost:5000/api

# Health Check
GET /

# Autenticación (Bearer Token)
Authorization: Bearer <jwt_token>
```

### Estructura de Respuestas Estándar

#### ✅ Éxito
```json
{
  "success": true,
  "message": "Operación completada",
  "data": { /* datos solicitados */ }
}
```

#### ❌ Error
```json
{
  "success": false,
  "error_type": "ValidationError|ServerError|Conflict|QuotaExceeded",
  "message": "Descripción amigable del error"
}
```

### Endpoints Principales

| Método | Endpoint | Descripción | Archivo |
|--------|----------|-------------|---------|
| GET | `/plots` | Listar parcelas | [Dashboard](./DASHBOARD_ROUTES.md) |
| POST | `/plots` | Crear parcela | [Dashboard](./DASHBOARD_ROUTES.md) |
| GET | `/plots/{id}` | Obtener parcela | [Dashboard](./DASHBOARD_ROUTES.md) |
| PUT | `/plots/{id}` | Actualizar parcela | [Dashboard](./DASHBOARD_ROUTES.md) |
| DELETE | `/plots/{id}` | Eliminar parcela | [Dashboard](./DASHBOARD_ROUTES.md) |
| POST | `/plots/{id}/oracle` | Simulación MarketOracle | [Dashboard](./DASHBOARD_ROUTES.md) |
| POST | `/diagnostics/plot/{id}` | Diagnóstico AI | [Diagnostics](./DIAGNOSTICS_ROUTES.md) |
| GET | `/diagnostics/weather/{id}` | Clima y pronóstico | [Diagnostics](./DIAGNOSTICS_ROUTES.md) |

---

## 📋 Documentación Adicional

- [README.md](./README.md) - Guía de instalación y configuración
- [ARCHIVOS.md](./ARCHIVOS.md) - Descripción de archivos del proyecto
- [INDEX.md](./INDEX.md) - Portal principal de documentación

---

## ⚠️ Estado de la Documentación

- ✅ **Dashboard Routes** - Documentación completa y actualizada
- ✅ **Diagnostics Routes** - Documentación completa y actualizada
- 🔄 **Market Intel Routes** - Pendiente de implementación
- 🔄 **Social Nexus Routes** - Pendiente de implementación

---

**Versión de Documentación:** 2.0  
**Última Actualización:** 2026-02-02  
**Recomendación:** Usa [INDEX.md](./INDEX.md) como punto de entrada principal
