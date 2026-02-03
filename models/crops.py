from models.database import db

class Crop(db.Model):
    __tablename__ = 'crops'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), unique=True, nullable=False)
    recommended_zone = db.Column(db.String(20), nullable=False)  # COSTA, SIERRA, SELVA
    difficulty = db.Column(db.String(50), nullable=False)
    image_keyword = db.Column(db.String(100), nullable=False)  # Para loremflickr
    base_yield_ton = db.Column(db.Float, nullable=False)  # Rendimiento promedio
    
    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'recommended_zone': self.recommended_zone,
            'difficulty': self.difficulty,
            'image_keyword': self.image_keyword,
            'base_yield_ton': self.base_yield_ton
        }