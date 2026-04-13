from app import db
from datetime import datetime

class AdminToken(db.Model):
    # Token estático de autenticación para administradores
    __tablename__ = 'admin_tokens'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), nullable=False)
    token = db.Column(db.String(255), nullable=False, unique=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'token': self.token,
            'created_at': self.created_at.isoformat()
        }

class Workshop(db.Model):
    # Modelo para representar un taller de formación
    __tablename__ = 'workshops'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)
    location = db.Column(db.String(255), nullable=False)
    category = db.Column(db.String(100), nullable=False)  # tecnología, emprendimiento, habilidades blandas
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relación con las inscripciones
    registrations = db.relationship('Registration', backref='workshop', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        """Convertir el modelo a diccionario"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'date': self.date.isoformat(),
            'time': self.time.isoformat(),
            'location': self.location,
            'category': self.category,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'total_registrations': len(self.registrations)
        }

class Registration(db.Model):
    # Modelo para representar una inscripción a un taller
    __tablename__ = 'registrations'
    
    id = db.Column(db.Integer, primary_key=True)
    workshop_id = db.Column(db.Integer, db.ForeignKey('workshops.id'), nullable=False)
    student_name = db.Column(db.String(255), nullable=False)
    student_email = db.Column(db.String(255), nullable=False)
    student_phone = db.Column(db.String(20), nullable=True)
    registered_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Índice único para evitar duplicados
    __table_args__ = (
        db.UniqueConstraint('workshop_id', 'student_email', name='unique_workshop_student'),
    )
    
    def to_dict(self):
        """Convertir el modelo a diccionario"""
        return {
            'id': self.id,
            'workshop_id': self.workshop_id,
            'student_name': self.student_name,
            'student_email': self.student_email,
            'student_phone': self.student_phone,
            'registered_at': self.registered_at.isoformat()
        }
