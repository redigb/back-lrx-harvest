from datetime import datetime
from models.database import db

class Plot(db.Model):
    __tablename__ = 'plots'
    
    id = db.Column(db.Integer, primary_key=True)
    owner_id = db.Column(db.String(255), nullable=False, index=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    area_hectares = db.Column(db.Float, nullable=False)
    crop_type = db.Column(db.String(100))
    is_public = db.Column(db.Boolean, default=False)
    quality_score = db.Column(db.Integer, default=0)
    
    # Suelo y Clima para MarketOracle
    soil_ph = db.Column(db.Float, default=6.5)  # pH estándar
    soil_ec = db.Column(db.Float, default=1.2)  # Conductividad Eléctrica dS/m
    soil_texture = db.Column(db.String(50), default='franco')  # Textura del suelo
    avg_radiation = db.Column(db.Float, default=18.5)  # MJ/m²/día
    humidity = db.Column(db.Float, default=65.0)  # Porcentaje
    
    # Resultados de MarketOracle
    success_probability = db.Column(db.Float)  # 0.0 - 1.0
    estimated_yield = db.Column(db.Float)  # toneladas
    production_days = db.Column(db.Integer)  # días de ciclo
    viability_zone = db.Column(db.String(20))  # VERDE/AMARILLA/ROJA
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'owner_id': self.owner_id,
            'name': self.name,
            'description': self.description,
            'latitude': self.latitude,
            'longitude': self.longitude,
            'area_hectares': self.area_hectares,
            'crop_type': self.crop_type,
            'is_public': self.is_public,
            'quality_score': self.quality_score,
            'soil_ph': self.soil_ph,
            'soil_ec': self.soil_ec,
            'soil_texture': self.soil_texture,
            'avg_radiation': self.avg_radiation,
            'humidity': self.humidity,
            'success_probability': self.success_probability,
            'estimated_yield': self.estimated_yield,
            'production_days': self.production_days,
            'viability_zone': self.viability_zone,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }