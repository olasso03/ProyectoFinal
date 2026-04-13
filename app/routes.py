from flask import Blueprint, jsonify, request
from app import db
from app.models import Workshop, Registration, AdminToken
from datetime import datetime
from functools import wraps

bp = Blueprint('api', __name__)


def admin_required(fn):
    """Decorador: verifica que el header Authorization contenga un token admin válido en la BD"""
    @wraps(fn)
    def wrapper(*args, **kwargs):
        token = request.headers.get('Authorization')
        if not token:
            return jsonify({'error': 'Token requerido en el header Authorization'}), 401
        admin = AdminToken.query.filter_by(token=token).first()
        if not admin:
            return jsonify({'error': 'Token inválido'}), 401
        return fn(*args, **kwargs)
    return wrapper

# ============= WORKSHOPS ENDPOINTS =============

@bp.route('/workshops', methods=['GET'])
def get_workshops():
    # Obtener todos los talleres disponibles
    try:
        workshops = Workshop.query.all()
        return jsonify([workshop.to_dict() for workshop in workshops]), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/workshops/<int:workshop_id>', methods=['GET'])
def get_workshop(workshop_id):
    # Obtener los detalles de un taller específico
    try:
        workshop = Workshop.query.get(workshop_id)
        if not workshop:
            return jsonify({'error': 'Taller no encontrado'}), 404
        
        # Obtener las inscripciones del taller
        registrations = Registration.query.filter_by(workshop_id=workshop_id).all()
        
        workshop_data = workshop.to_dict()
        workshop_data['registrations'] = [reg.to_dict() for reg in registrations]
        
        return jsonify(workshop_data), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@bp.route('/workshops', methods=['POST'])
@admin_required
def create_workshop():
    # Crear un nuevo taller (solo administradores)
    try:
        data = request.get_json()
        
        # Validar campos requeridos
        required_fields = ['name', 'description', 'date', 'time', 'location', 'category']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Campo requerido: {field}'}), 400
        
        # Crear nuevo taller
        workshop = Workshop(
            name=data['name'],
            description=data['description'],
            date=datetime.strptime(data['date'], '%Y-%m-%d').date(),
            time=datetime.strptime(data['time'], '%H:%M').time(),
            location=data['location'],
            category=data['category']
        )
        
        db.session.add(workshop)
        db.session.commit()
        
        return jsonify({
            'message': 'Taller creado exitosamente',
            'workshop': workshop.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/workshops/<int:workshop_id>', methods=['PUT'])
@admin_required
def update_workshop(workshop_id):
    # Modificar un taller existente (solo administradores)
    try:
        workshop = Workshop.query.get(workshop_id)
        if not workshop:
            return jsonify({'error': 'Taller no encontrado'}), 404
        
        data = request.get_json()
        
        # Actualizar campos si están presentes
        if 'name' in data:
            workshop.name = data['name']
        if 'description' in data:
            workshop.description = data['description']
        if 'date' in data:
            workshop.date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        if 'time' in data:
            workshop.time = datetime.strptime(data['time'], '%H:%M').time()
        if 'location' in data:
            workshop.location = data['location']
        if 'category' in data:
            workshop.category = data['category']
        
        workshop.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Taller actualizado exitosamente',
            'workshop': workshop.to_dict()
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/workshops/<int:workshop_id>', methods=['DELETE'])
@admin_required
def delete_workshop(workshop_id):
    # Eliminar un taller (solo administradores)
    try:
        workshop = Workshop.query.get(workshop_id)
        if not workshop:
            return jsonify({'error': 'Taller no encontrado'}), 404
        
        db.session.delete(workshop)
        db.session.commit()
        
        return jsonify({
            'message': 'Taller eliminado exitosamente'
        }), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

# ============= REGISTRATION ENDPOINTS =============

@bp.route('/workshops/<int:workshop_id>/register', methods=['POST'])
def register_to_workshop(workshop_id):
    # Registrar a un estudiante en un taller (no requiere autenticación)
    try:
        workshop = Workshop.query.get(workshop_id)
        if not workshop:
            return jsonify({'error': 'Taller no encontrado'}), 404

        data = request.get_json()

        required_fields = ['student_name', 'student_email']
        for field in required_fields:
            if not data or field not in data:
                return jsonify({'error': f'Campo requerido: {field}'}), 400

        existing_registration = Registration.query.filter_by(
            workshop_id=workshop_id,
            student_email=data['student_email']
        ).first()

        if existing_registration:
            return jsonify({'error': 'El estudiante ya está registrado en este taller'}), 409

        registration = Registration(
            workshop_id=workshop_id,
            student_name=data['student_name'],
            student_email=data['student_email'],
            student_phone=data.get('student_phone')
        )

        db.session.add(registration)
        db.session.commit()

        return jsonify({
            'message': 'Inscripción realizada exitosamente',
            'registration': registration.to_dict()
        }), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@bp.route('/workshops/<int:workshop_id>/registrations', methods=['GET'])
@admin_required
def get_workshop_registrations(workshop_id):
    # Obtener todas las inscripciones de un taller (solo admin)
    try:
        workshop = Workshop.query.get(workshop_id)
        if not workshop:
            return jsonify({'error': 'Taller no encontrado'}), 404
        
        registrations = Registration.query.filter_by(workshop_id=workshop_id).all()
        
        return jsonify({
            'workshop_id': workshop_id,
            'workshop_name': workshop.name,
            'total_registrations': len(registrations),
            'registrations': [reg.to_dict() for reg in registrations]
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ============= HEALTH CHECK =============

@bp.route('/health', methods=['GET'])
def health_check():
    # Endpoint para verificar que la API está activa
    return jsonify({'status': 'API activa'}), 200
