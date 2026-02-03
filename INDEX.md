# LRX Harvest Backend - Documentación

## 📋 Índice de Documentación

Bienvenido a la documentación del backend LRX Harvest. Esta guía está organizada por módulos para facilitar la navegación y consulta rápida.

---

## 🚀 Endpoints Principales

### [Dashboard Routes](./DASHBOARD_ROUTES.md)
Gestión completa de parcelas y simulación de viabilidad con MarketOracle.

**Endpoints incluidos:**
- `GET /plots` - Listar parcelas del usuario
- `POST /plots` - Crear nueva parcela (con validaciones)
- `GET /plots/{id}` - Obtener parcela específica
- `PUT /plots/{id}` - Actualizar parcela
- `DELETE /plots/{id}` - Eliminar parcela
- `POST /plots/{id}/oracle` - Simulación MarketOracle

**Características destacadas:**
- ✅ Límite de 5 parcelas (versión demo)
- ✅ Validación de unicidad (nombre/coordenadas)
- ✅ Respuestas estandarizadas
- ✅ Integración con MarketOracle

---

### [Diagnostics Routes](./DIAGNOSTICS_ROUTES.md)
Análisis agrícola con Gemini AI y datos meteorológicos.

**Endpoints incluidos:**
- `POST /diagnostics/plot/{id}` - Diagnóstico de parcela
- `GET /diagnostics/plot/{id}/history` - Historial de diagnósticos
- `GET /diagnostics/weather/{id}` - Datos meteorológicos

**Tipos de diagnóstico:**
- `general` - Análisis completo
- `pests` - Manejo de plagas
- `yield` - Optimización de rendimiento
- `sustainability` - Prácticas sostenibles

---

## 🔧 Configuración General

### Autenticación
- **Método:** Bearer Token (JWT de Clerk)
- **Modo Desarrollo:** ID de prueba `user_2test_harvest_2026` si falta token
- **Headers:** `Authorization: Bearer <token>`

### Base URLs
- **Local:** `http://localhost:5000/api`
- **Health Check:** `GET /`

### Estructura de Respuestas

#### ✅ Éxito
```json
{
  "success": true,
  "message": "Operación completada exitosamente",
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

---

## 🏗️ Arquitectura del Sistema

```
back-lrx-harvest/
├── routes/
│   ├── dashboard.py     → DASHBOARD_ROUTES.md
│   └── diagnostics.py   → DIAGNOSTICS_ROUTES.md
├── services/
│   ├── gemini_agent.py  # Análisis con Gemini AI
│   └── market_intel.py  # MarketOracle y datos de mercado
├── models/
│   ├── database.py      # Configuración SQLAlchemy
│   └── plots.py         # Modelo Plot extendido
├── auth/
│   └── middleware.py    # Autenticación JWT
└── config.py            # Configuración centralizada
```

---

## 🔑 Características Técnicas

### Security & Auth
- ✅ JWT validation con Clerk
- ✅ Modo simulación para desarrollo
- ✅ Filtro por owner_id en todas las operaciones
- ✅ Validación de recursos por usuario

### Data & Models
- ✅ SQLAlchemy ORM con PostgreSQL/SQLite
- ✅ Modelo Plot con campos extendidos
- ✅ Relaciones usuario → parcelas
- ✅ Campos de suelo y clima para MarketOracle

### AI Integration
- ✅ Gemini 3 para diagnósticos agrícolas
- ✅ MarketOracle para simulación de viabilidad
- ✅ Análisis de suelo y clima
- ✅ Recomendaciones personalizadas

### API Standards
- ✅ Respuestas JSON consistentes
- ✅ Códigos HTTP apropiados
- ✅ Manejo centralizado de errores
- ✅ Documentación completa

---

## 📝 Documentación Adicional

- [API_DOCS.md](./API_DOCS.md) - Documentación consolidada (legacy)
- [README.md](./README.md) - Guía de inicio y configuración
- [ARCHIVOS.md](./ARCHIVOS.md) - Descripción de archivos del proyecto

---

## 🚨 Próximos Módulos

### Market Intel Routes (Pendiente)
- Precios de commodities
- Tendencias de mercado
- Análisis competitivo

### Social Nexus Routes (Pendiente)
- Parcelas públicas
- Rankings de calidad
- Comunidad agrícola

---

## 💡 Notas para Desarrolladores

1. **Modo Desarrollo:** Configurar `FLASK_ENV=development` para usar usuario de prueba
2. **Variables de Entorno:** Copiar `.env.example` a `.env` y configurar claves
3. **Base de Datos:** SQLite para desarrollo, PostgreSQL para producción
4. **Rate Limiting:** No implementado en esta versión
5. **Paginación:** Planificada para futuras versiones

---

**Última Actualización:** 2026-02-02  
**Versión:** 1.0.0-demo  
**Estado:** ✅ Activo