from flask import Blueprint, request, jsonify
from auth.middleware import token_required
from models.database import db
from models.plots import Plot
from services.market_intel import MarketOracle, RegionalRecommender

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/plots', methods=['GET'])
@token_required
def get_plots(current_user_id):
    try:
        plots = Plot.query.filter_by(owner_id=current_user_id).all()
        return jsonify([plot.to_dict() for plot in plots])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/plots', methods=['POST'])
@token_required
def create_plot(current_user_id):
    try:
        data = request.get_json()
        
        # Validación de campos obligatorios
        if not data or not all(k in data for k in ['name', 'latitude', 'longitude', 'area_hectares']):
            return jsonify({
                'success': False,
                'error_type': 'ValidationError',
                'message': 'Faltan campos obligatorios: name, latitude, longitude, area_hectares'
            }), 400
        
        # 1. Validación de Cuota (Demo - Límite 5 parcelas)
        existing_plots_count = Plot.query.filter_by(owner_id=current_user_id).count()
        if existing_plots_count >= 5:
            return jsonify({
                'success': False,
                'error_type': 'QuotaExceeded',
                'message': 'Límite de la versión Demo alcanzado (5 parcelas).'
            }), 403
        
        # 2. Validación de Unicidad - Nombre duplicado
        name_duplicate = Plot.query.filter_by(owner_id=current_user_id, name=data['name']).first()
        if name_duplicate:
            return jsonify({
                'success': False,
                'error_type': 'Conflict',
                'message': 'Ya existe una parcela con este nombre.'
            }), 409
        
        # 2. Validación de Unicidad - Coordenadas duplicadas
        latitude = float(data['latitude'])
        longitude = float(data['longitude'])
        coordinates_duplicate = Plot.query.filter_by(
            owner_id=current_user_id,
            latitude=latitude,
            longitude=longitude
        ).first()
        if coordinates_duplicate:
            return jsonify({
                'success': False,
                'error_type': 'Conflict',
                'message': 'Ya existe una parcela en esta ubicación.'
            }), 409
        
        # 3. Red de Seguridad - Default para soil_texture
        soil_texture = data.get('soil_texture', 'Franco')
        
        # 4. Creación de la parcela
        plot = Plot(
            owner_id=current_user_id,
            name=data['name'],
            description=data.get('description', ''),
            latitude=latitude,
            longitude=longitude,
            area_hectares=float(data['area_hectares']),
            crop_type=data.get('crop_type', ''),
            is_public=data.get('is_public', False),
            soil_texture=soil_texture
        )
        
        db.session.add(plot)
        db.session.commit()
        
        # 5. Respuesta estandarizada de éxito
        return jsonify({
            'success': True,
            'message': 'Parcela registrada correctamente',
            'data': plot.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error_type': 'ServerError',
            'message': f'Error procesando el chat: {str(e)}'
        }), 500

@dashboard_bp.route('/plots/<int:plot_id>/reset', methods=['POST'])
@token_required
def reset_plot_simulation(current_user_id, plot_id):
    try:
        # Buscar parcela por ID y Owner
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({
                'success': False,
                'error_type': 'NotFound',
                'message': 'Parcela no encontrada'
            }), 404
        
        # Limpieza Dura de valores de simulación
        plot.success_probability = None
        plot.estimated_yield = None
        plot.production_days = None
        plot.viability_zone = None
        
        # Opcional: Borrar historial de chat asociado
        from models.chat import ChatMessage
        deleted_messages = ChatMessage.query.filter_by(plot_id=plot_id).delete()
        
        # Guardar cambios
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Simulación reiniciada. Parcela lista para nuevo cultivo.',
            'data': {
                'plot_id': plot_id,
                'plot_name': plot.name,
                'simulation_fields_reset': True,
                'chat_messages_deleted': deleted_messages,
                'reset_plot_data': plot.to_dict()
            }
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error_type': 'ServerError',
            'message': f'Error reiniciando simulación: {str(e)}'
        }), 500

@dashboard_bp.route('/plots/<int:plot_id>', methods=['GET'])
@token_required
def get_plot(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({'error': 'Plot not found'}), 404
        
        return jsonify(plot.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/plots/<int:plot_id>', methods=['PUT'])
@token_required
def update_plot(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({'error': 'Plot not found'}), 404
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Update basic fields
        if 'name' in data:
            plot.name = data['name']
        if 'description' in data:
            plot.description = data['description']
        if 'latitude' in data:
            plot.latitude = float(data['latitude'])
        if 'longitude' in data:
            plot.longitude = float(data['longitude'])
        if 'area_hectares' in data:
            plot.area_hectares = float(data['area_hectares'])
        if 'crop_type' in data:
            plot.crop_type = data['crop_type']
        if 'is_public' in data:
            plot.is_public = bool(data['is_public'])
        if 'quality_score' in data:
            plot.quality_score = int(data['quality_score'])
        
        # Update soil and climate fields for MarketOracle
        if 'soil_ph' in data:
            plot.soil_ph = float(data['soil_ph'])
        if 'soil_ec' in data:
            plot.soil_ec = float(data['soil_ec'])
        if 'soil_texture' in data:
            plot.soil_texture = data['soil_texture']
        if 'avg_radiation' in data:
            plot.avg_radiation = float(data['avg_radiation'])
        if 'humidity' in data:
            plot.humidity = float(data['humidity'])
        
        db.session.commit()
        return jsonify(plot.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/plots/<int:plot_id>', methods=['DELETE'])
@token_required
def delete_plot(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({'error': 'Plot not found'}), 404
        
        db.session.delete(plot)
        db.session.commit()
        
        return jsonify({'message': 'Plot deleted successfully'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500

@dashboard_bp.route('/plots/<int:plot_id>/recommendations', methods=['GET'])
@token_required
def get_plot_recommendations(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({
                'success': False,
                'error_type': 'NotFound',
                'message': 'Parcela no encontrada'
            }), 404
        
        # Obtener recomendaciones regionales
        result = RegionalRecommender.get_recommendations(plot_id)
        
        if 'error' in result:
            return jsonify({
                'success': False,
                'error_type': 'ServerError',
                'message': result['error']
            }), 500
        
        return jsonify({
            'success': True,
            'message': 'Recomendaciones obtenidas exitosamente',
            'data': result
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error_type': 'ServerError',
            'message': 'Error al obtener recomendaciones'
        }), 500

@dashboard_bp.route('/plots/<int:plot_id>/oracle', methods=['POST'])
@token_required
def oracle_simulation(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({'error': 'Plot not found'}), 404
        
        data = request.get_json()
        crop_type = data.get('crop_type', plot.crop_type) if data else plot.crop_type
        technological_improvements = data.get('technological_improvements') if data else None
        
        if not crop_type:
            return jsonify({
                'success': False,
                'error_type': 'ValidationError',
                'message': 'crop_type is required for simulation'
            }), 400
        
        # Ejecutar simulación con MarketOracle
        result = MarketOracle.simulate_viability(plot_id, crop_type, technological_improvements)
        
        if 'error' in result:
            return jsonify(result), 500
        
        return jsonify({
            'plot_id': plot_id,
            'crop_type': crop_type,
            'simulation': result,
            'updated_plot': plot.to_dict()
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500