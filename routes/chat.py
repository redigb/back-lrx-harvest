from flask import Blueprint, request, jsonify
from auth.middleware import token_required
from models.database import db
from models.plots import Plot
from models.chat import ChatMessage
from services.gemini_agent import chat_with_context

chat_bp = Blueprint('chat', __name__)

@chat_bp.route('/plots/<int:plot_id>/chat', methods=['POST'])
@token_required
def chat_with_plot(current_user_id, plot_id):
    try:
        # Verificar que la parcela pertenece al usuario
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({
                'success': False,
                'error_type': 'NotFound',
                'message': 'Parcela no encontrada'
            }), 404
        
        # Obtener mensaje del usuario
        data = request.get_json()
        if not data or 'message' not in data:
            return jsonify({
                'success': False,
                'error_type': 'ValidationError',
                'message': 'El campo "message" es requerido'
            }), 400
        
        user_message = data['message']
        
        # Guardar mensaje del usuario
        user_chat = ChatMessage(
            plot_id=plot_id,
            role='user',
            content=user_message
        )
        db.session.add(user_chat)
        
        # Obtener respuesta de Gemini
        ai_response = chat_with_context(plot_id, user_message)
        
        # LÓGICA DE DISPARO (TRIGGER)
        plot_updated = False
        update_note = ""
        
        if ai_response.get('trigger_update', False) and ai_response.get('new_stats'):
            new_stats = ai_response['new_stats']
            
            # Actualizar la parcela con nuevas estadísticas
            if 'success_probability' in new_stats:
                plot.success_probability = float(new_stats['success_probability'])
                plot_updated = True
            
            if 'estimated_yield' in new_stats:
                plot.estimated_yield = float(new_stats['estimated_yield'])
                plot_updated = True
            
            if plot_updated:
                db.session.commit()
                update_note = " [Simulación Actualizada]"
        
        # Guardar respuesta del asistente
        assistant_content = ai_response.get('text_response', '') + update_note
        assistant_chat = ChatMessage(
            plot_id=plot_id,
            role='assistant',
            content=assistant_content
        )
        db.session.add(assistant_chat)
        db.session.commit()
        
        # Construir respuesta
        response_data = {
            'success': True,
            'message': 'Mensaje procesado exitosamente',
            'data': {
                'plot_id': plot_id,
                'user_message': user_message,
                'ai_response': ai_response.get('text_response', ''),
                'plot_updated': plot_updated,
                'updated_plot': plot.to_dict() if plot_updated else None,
                'messages': [
                    user_chat.to_dict(),
                    assistant_chat.to_dict()
                ]
            }
        }
        
        return jsonify(response_data)
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error_type': 'ServerError',
            'message': f'Error procesando el chat: {str(e)}'
        }), 500

@chat_bp.route('/plots/<int:plot_id>/chat/history', methods=['GET'])
@token_required
def get_chat_history(current_user_id, plot_id):
    try:
        # Verificar que la parcela pertenece al usuario
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({
                'success': False,
                'error_type': 'NotFound',
                'message': 'Parcela no encontrada'
            }), 404
        
        # Obtener historial de chat ordenado por timestamp
        messages = ChatMessage.query.filter_by(plot_id=plot_id).order_by(ChatMessage.timestamp.asc()).all()
        
        return jsonify({
            'success': True,
            'message': 'Historial obtenido exitosamente',
            'data': {
                'plot_id': plot_id,
                'plot_name': plot.name,
                'total_messages': len(messages),
                'messages': [msg.to_dict() for msg in messages]
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error_type': 'ServerError',
            'message': f'Error obteniendo historial: {str(e)}'
        }), 500

@chat_bp.route('/plots/<int:plot_id>/chat/clear', methods=['DELETE'])
@token_required
def clear_chat_history(current_user_id, plot_id):
    try:
        # Verificar que la parcela pertenece al usuario
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({
                'success': False,
                'error_type': 'NotFound',
                'message': 'Parcela no encontrada'
            }), 404
        
        # Eliminar todos los mensajes del chat de esta parcela
        deleted_count = ChatMessage.query.filter_by(plot_id=plot_id).delete()
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': f'Historial eliminado exitosamente ({deleted_count} mensajes)',
            'data': {
                'plot_id': plot_id,
                'deleted_messages': deleted_count
            }
        })
        
    except Exception as e:
        db.session.rollback()
        return jsonify({
            'success': False,
            'error_type': 'ServerError',
            'message': f'Error eliminando historial: {str(e)}'
        }), 500