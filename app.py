"""
WealthWise AI - Phase 4: API Integrations
"""
from flask import Flask, render_template, request, jsonify
import os
from datetime import datetime
from core.analyzer import FinancialAnalyzer

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Initialize the financial analyzer with market data
analyzer = FinancialAnalyzer(use_market_data=True, use_ml=True)

@app.route('/')
def index():
    """Homepage with market overview"""
    try:
        # Get market context for the dashboard
        market_context = analyzer.api_manager.get_market_context() if analyzer.api_manager else None
        return render_template('index.html', 
                             current_year=datetime.now().year,
                             market_context=market_context)
    except Exception as e:
        print(f"Market data error: {e}")
        return render_template('index.html', 
                             current_year=datetime.now().year,
                             market_context=None)

@app.route('/analyze', methods=['POST'])
def analyze_finances():
    """Analyze financial health with market context"""
    try:
        # Get form data
        user_data = {
            'age': int(request.form['age']),
            'monthly_income': float(request.form['monthly_income']),
            'monthly_expenses': float(request.form['monthly_expenses']),
            'housing_cost': float(request.form['housing_cost']),
            'emergency_savings': float(request.form['emergency_savings']),
            'retirement_savings': float(request.form['retirement_savings']),
            'monthly_savings': float(request.form['monthly_savings']),
            'total_monthly_debt': float(request.form['total_monthly_debt'])
        }
        
        # Perform analysis with market context
        results = analyzer.analyze_financial_health(user_data, include_market_context=True)
        
        return render_template('results.html', 
                             results=results, 
                             user_data=user_data,
                             current_year=datetime.now().year)
        
    except Exception as e:
        return render_template('index.html', 
                             error=f"Analysis error: {str(e)}",
                             current_year=datetime.now().year)

@app.route('/api/market-data')
def api_market_data():
    """API endpoint for market data"""
    try:
        market_context = analyzer.api_manager.get_market_context() if analyzer.api_manager else None
        return jsonify({
            'success': True,
            'market_data': market_context
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/quick-analysis', methods=['POST'])
def api_quick_analysis():
    """API endpoint for quick analysis"""
    try:
        data = request.get_json()
        user_data = {
            'age': int(data['age']),
            'monthly_income': float(data['monthly_income']),
            'monthly_expenses': float(data['monthly_expenses']),
            'housing_cost': float(data['housing_cost']),
            'emergency_savings': float(data['emergency_savings']),
            'retirement_savings': float(data['retirement_savings']),
            'monthly_savings': float(data['monthly_savings']),
            'total_monthly_debt': float(data['total_monthly_debt'])
        }
        
        results = analyzer.analyze_financial_health(user_data, include_market_context=True)
        
        return jsonify({
            'success': True,
            'results': results
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/health')
def health_check():
    return {
        'status': 'healthy', 
        'version': '4.0.0', 
        'phase': 'API Integrations',
        'timestamp': datetime.now().isoformat()
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

@app.route('/api/ml-stats')
def api_ml_stats():
    """API endpoint for ML learning statistics"""
    try:
        ml_stats = analyzer.get_ml_stats()
        return jsonify({
            'success': True,
            'ml_stats': ml_stats
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/feedback', methods=['POST'])
def api_feedback():
    """API endpoint for user feedback to improve ML models"""
    try:
        data = request.get_json()
        
        # In a real application, you'd store this feedback
        # and use it to improve the ML models
        feedback_data = {
            'user_id': data.get('user_id', 'anonymous'),
            'analysis_id': data.get('analysis_id'),
            'feedback_type': data.get('feedback_type'),
            'rating': data.get('rating'),
            'comments': data.get('comments'),
            'timestamp': datetime.now().isoformat()
        }
        
        # Log feedback (in production, store in database)
        print(f"User feedback received: {feedback_data}")
        
        return jsonify({
            'success': True,
            'message': 'Thank you for your feedback! This helps improve our AI models.',
            'feedback_id': datetime.now().strftime('%Y%m%d%H%M%S')
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

@app.route('/dashboard')
def dashboard():
    """Comprehensive dashboard with ML insights"""
    try:
        # Get market context
        market_context = analyzer.api_manager.get_market_context() if analyzer.api_manager else None
        
        # Get ML statistics
        ml_stats = analyzer.get_ml_stats()
        
        return render_template('dashboard.html',
                             market_context=market_context,
                             ml_stats=ml_stats,
                             current_year=datetime.now().year)
    except Exception as e:
        return render_template('dashboard.html',
                             error=str(e),
                             current_year=datetime.now().year)

@app.route('/health')
def health_check():
    ml_stats = analyzer.get_ml_stats()
    return {
        'status': 'healthy', 
        'version': '5.0.0', 
        'phase': 'Machine Learning',
        'timestamp': datetime.now().isoformat(),
        'ml_enabled': ml_stats.get('ml_enabled', True),
        'training_examples': ml_stats.get('training_examples', 0)
    }

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)