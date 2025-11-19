"""
Enhanced Financial Analyzer - Phase 5
Now includes machine learning predictions
"""

from .financial_rules import FinancialRules
from api import APIManager
from ml.predictor import FinancialPredictor

class FinancialAnalyzer:
    def __init__(self, use_market_data=True, use_ml=True):
        self.rules_engine = FinancialRules()
        self.api_manager = APIManager() if use_market_data else None
        self.ml_predictor = FinancialPredictor() if use_ml else None
        self.base_score = 100
    
    def analyze_financial_health(self, user_data, include_market_context=True, include_ml_predictions=True):
        """
        Analyze user's financial health with market context and ML predictions
        """
        # Calculate derived metrics
        metrics = self._calculate_metrics(user_data)
        
        # Get market context if enabled
        market_context = None
        if include_market_context and self.api_manager:
            try:
                market_context = self.api_manager.get_market_context()
            except Exception as e:
                print(f"Market data unavailable: {e}")
                market_context = None
        
        # Apply all financial rules
        score = self.base_score
        recommendations = []
        
        for category, ruleset in self.rules_engine.rules.items():
            category_applied = False
            
            for rule in ruleset['rules']:
                if rule['condition'](user_data):
                    # Apply weighted score impact
                    weighted_impact = rule['score_impact'] * ruleset['weight']
                    score += weighted_impact
                    
                    # Generate explanation
                    explanation = rule['explanation'](user_data) if rule['explanation'] else "Based on financial analysis"
                    
                    # Add recommendation
                    recommendations.append({
                        'category': category,
                        'message': rule['recommendation'],
                        'severity': rule['severity'],
                        'explanation': explanation,
                        'score_impact': weighted_impact,
                        'weight': ruleset['weight'],
                        'market_aware': False,
                        'ml_enhanced': False
                    })
                    
                    category_applied = True
                    break
            
            if not category_applied:
                recommendations.append({
                    'category': category,
                    'message': f"✅ {ruleset['description']} - No issues detected",
                    'severity': 'good',
                    'explanation': f"Your {ruleset['description'].lower()} appears to be in good standing",
                    'score_impact': 0,
                    'weight': ruleset['weight'],
                    'market_aware': False,
                    'ml_enhanced': False
                })
        
        # Get ML predictions if enabled
        ml_predictions = None
        if include_ml_predictions and self.ml_predictor:
            try:
                ml_predictions = self.ml_predictor.predict_financial_trajectory(user_data, market_context)
                
                # Add ML-enhanced score
                if ml_predictions.get('ml_enhanced', False):
                    score = min(100, score + ml_predictions['improvement_potential'])
                
                # Add ML-powered recommendations
                ml_recommendations = self._generate_ml_recommendations(user_data, ml_predictions)
                recommendations.extend(ml_recommendations)
                
            except Exception as e:
                print(f"ML prediction error: {e}")
                ml_predictions = None
        
        # Enhance recommendations with market context
        if market_context and self.api_manager:
            recommendations = self.api_manager.enhance_recommendations(
                recommendations, user_data, market_context
            )
        
        # Get investment ideas based on risk profile
        investment_ideas = []
        if self.api_manager:
            risk_profile = self._determine_risk_profile(user_data, score, ml_predictions)
            investment_ideas = self.api_manager.get_investment_ideas(risk_profile)
        
        # Ensure score is within bounds
        final_score = max(0, min(100, score))
        
        # Prepare results
        results = {
            'final_score': round(final_score),
            'grade': self._calculate_grade(final_score),
            'recommendations': self._sort_recommendations(recommendations),
            'metrics': metrics,
            'market_context': market_context,
            'investment_ideas': investment_ideas,
            'risk_profile': self._determine_risk_profile(user_data, final_score, ml_predictions),
            'analysis_date': self._get_current_timestamp()
        }
        
        # Add ML predictions to results
        if ml_predictions:
            results['ml_predictions'] = ml_predictions
            results['ml_insights'] = self.ml_predictor.get_cluster_insights(ml_predictions['user_cluster'])
        
        # Learn from this analysis for future improvements
        if self.ml_predictor:
            self.ml_predictor.learn_from_analysis(user_data, results)
        
        return results
    
    def _generate_ml_recommendations(self, user_data, ml_predictions):
        """Generate ML-powered personalized recommendations"""
        recommendations = []
        
        if not ml_predictions.get('ml_enhanced', False):
            return recommendations
        
        # Add improvement potential recommendation
        improvement = ml_predictions['improvement_potential']
        if improvement > 10:
            recommendations.append({
                'category': 'ml_improvement',
                'message': '🎯 High Improvement Potential Detected',
                'severity': 'good',
                'explanation': f'ML analysis shows you could improve your score by {improvement:.1f} points with optimized financial strategies.',
                'score_impact': 0,
                'weight': 0.1,
                'market_aware': False,
                'ml_enhanced': True
            })
        
        # Add cluster-based recommendations
        cluster_insights = self.ml_predictor.get_cluster_insights(ml_predictions['user_cluster'])
        recommendations.append({
            'category': 'ml_cluster',
            'message': f'👥 Personalized Financial Profile',
            'severity': 'good',
            'explanation': f'You share characteristics with {cluster_insights["description"].lower()}. Focus on: {cluster_insights["recommended_focus"]}',
            'score_impact': 0,
            'weight': 0.1,
            'market_aware': False,
            'ml_enhanced': True
        })
        
        # Add confidence-based note
        confidence = ml_predictions['confidence']
        if confidence > 0.7:
            recommendations.append({
                'category': 'ml_confidence',
                'message': '🤖 High Confidence AI Analysis',
                'severity': 'good',
                'explanation': f'This analysis is based on {ml_predictions["training_examples"]} similar financial profiles with {confidence:.0%} confidence.',
                'score_impact': 0,
                'weight': 0.1,
                'market_aware': False,
                'ml_enhanced': True
            })
        
        return recommendations
    
    def _determine_risk_profile(self, user_data, score, ml_predictions=None):
        """Determine user's risk profile with ML insights"""
        age = user_data['age']
        
        # Use ML prediction if available and confident
        if ml_predictions and ml_predictions.get('ml_enhanced', False) and ml_predictions['confidence'] > 0.6:
            return ml_predictions['optimal_risk_profile']
        
        # Fallback to rule-based determination
        if age < 30:
            if score >= 80:
                return 'aggressive'
            elif score >= 60:
                return 'moderate'
            else:
                return 'conservative'
        elif age < 50:
            if score >= 85:
                return 'aggressive'
            elif score >= 70:
                return 'moderate'
            else:
                return 'conservative'
        else:
            if score >= 90:
                return 'moderate'
            else:
                return 'conservative'
    
    def _calculate_metrics(self, user_data):
        """Calculate key financial metrics"""
        monthly_income = user_data['monthly_income']
        
        return {
            'debt_ratio': user_data['total_monthly_debt'] / monthly_income,
            'housing_ratio': user_data['housing_cost'] / monthly_income,
            'savings_rate': user_data['monthly_savings'] / monthly_income,
            'emergency_coverage': user_data['emergency_savings'] / user_data['monthly_expenses'],
            'retirement_ratio': user_data['retirement_savings'] / (monthly_income * 12),
            'age_benchmark': self.rules_engine._get_retirement_benchmark(user_data['age'])
        }
    
    def _calculate_grade(self, score):
        """Convert numerical score to letter grade"""
        if score >= 90: return "A+"
        elif score >= 85: return "A"
        elif score >= 80: return "A-"
        elif score >= 75: return "B+"
        elif score >= 70: return "B"
        elif score >= 65: return "B-"
        elif score >= 60: return "C+"
        elif score >= 55: return "C"
        elif score >= 50: return "C-"
        elif score >= 40: return "D"
        else: return "F"
    
    def _sort_recommendations(self, recommendations):
        """Sort recommendations by severity priority"""
        priority_order = {'critical': 0, 'high': 1, 'medium': 2, 'good': 3, 'excellent': 4}
        return sorted(recommendations, key=lambda x: priority_order.get(x['severity'], 5))
    
    def _get_current_timestamp(self):
        """Get current timestamp for analysis"""
        from datetime import datetime
        return datetime.now().isoformat()
    
    def get_ml_stats(self):
        """Get ML learning statistics"""
        if self.ml_predictor:
            return self.ml_predictor.get_learning_stats()
        return {'ml_enabled': False}