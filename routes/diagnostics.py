from flask import Blueprint, request, jsonify
from auth.middleware import token_required
from models.database import db
from models.plots import Plot
from services.gemini_agent import analyze_plot

diagnostics_bp = Blueprint('diagnostics', __name__)

@diagnostics_bp.route('/diagnostics/plot/<int:plot_id>', methods=['POST'])
@token_required
def analyze_plot_diagnostic(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({'error': 'Plot not found'}), 404
        
        data = request.get_json()
        diagnostic_type = data.get('type', 'general') if data else 'general'
        
        # Get Gemini analysis
        result = analyze_plot(plot, diagnostic_type)
        
        return jsonify({
            'plot_id': plot_id,
            'diagnostic_type': diagnostic_type,
            'analysis': result,
            'timestamp': result.get('timestamp')
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@diagnostics_bp.route('/diagnostics/plot/<int:plot_id>/history', methods=['GET'])
@token_required
def get_diagnostics_history(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({'error': 'Plot not found'}), 404
        
        # This would integrate with a diagnostics history table in a real implementation
        # For now, return a placeholder response
        return jsonify({
            'plot_id': plot_id,
            'diagnostics': [],
            'message': 'Diagnostics history feature coming soon'
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@diagnostics_bp.route('/diagnostics/weather/<int:plot_id>', methods=['GET'])
@token_required
def get_weather_analysis(current_user_id, plot_id):
    try:
        plot = Plot.query.filter_by(id=plot_id, owner_id=current_user_id).first()
        if not plot:
            return jsonify({'error': 'Plot not found'}), 404
        
        # This would integrate with a weather API in a real implementation
        # For now, return a placeholder response
        return jsonify({
            'plot_id': plot_id,
            'location': {'latitude': plot.latitude, 'longitude': plot.longitude},
            'weather': {
                'temperature': 25.5,
                'humidity': 65,
                'rainfall': 2.3,
                'conditions': 'partly_cloudy'
            },
            'forecast': [
                {'day': 'tomorrow', 'temp_high': 28, 'temp_low': 18, 'rain_chance': 20},
                {'day': 'day_after', 'temp_high': 26, 'temp_low': 17, 'rain_chance': 40}
            ]
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 500