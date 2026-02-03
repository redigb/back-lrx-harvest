Backend de LRX-HARVEST



primero arracncar el entorno virtual: 
    si es que se viene trbajando:
      --->  venv\Scripts\activate
      una ves dentro que ocurra la amagia.




Arquitectura: 

/back-lrx-harvest
│── .env                # Secretos (Gemini, Clerk, DB)
│── requirements.txt    # Dependencias documentadas
│── app.py              # Punto de entrada (Inicia Flask)
│
├── /auth               # Bloque 1: Seguridad
│   └── middleware.py   # El portero: Valida tokens de Clerk
│
├── /models             # Bloque 2: Datos (Persistencia)
│   ├── database.py     # Configuración de SQLAlchemy
│   └── plots.py        # Definición de la Parcela (User_id, Lat/Lng, Privacidad)
│
├── /routes             # Bloque 3: Endpoints (Puertas de enlace)
│   ├── dashboard.py    # Rutas para ver tus terrenos
│   └── diagnostics.py  # Rutas para el escaneo de plagas (Gemini)
│
└── /services           # Bloque 4: Lógica de Negocio (El Cerebro)
    ├── gemini_agent.py # Comunicación con Gemini 3
    └── market_intel.py # Simulación de precios y tendencias
