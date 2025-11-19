"""
Machine Learning Predictor - Phase 5
Provides personalized financial predictions using ML
"""

import numpy as np
import pandas as pd
import joblib
import os
import json
from datetime import datetime
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

class FinancialPredictor:
    def __init__(self):
        self.models_dir = 'ml/models'
        self.data_dir = 'data'
        self.ensure_directories()
        
        # Initialize models
        self.score_predictor = None
        self.risk_assessor = None
        self.user_clusterer = None
        self.scaler = StandardScaler()
        
        self.load_models()
        self.training_data = self.load_training_data()
    
    def ensure_directories(self):
        """Create necessary directories for ML models"""
        os.makedirs(self.models_dir, exist_ok=True)
        os.makedirs(self.data_dir, exist_ok=True)
    
    def load_models(self):
        """Load trained ML models or initialize new ones"""
        try:
            self.score_predictor = joblib.load(f'{self.models_dir}/score_predictor.pkl')
            self.risk_assessor = joblib.load(f'{self.models_dir}/risk_assessor.pkl')
            self.user_clusterer = joblib.load(f'{self.models_dir}/user_clusterer.pkl')
            self.scaler = joblib.load(f'{self.models_dir}/scaler.pkl')
            print("✅ ML models loaded successfully")
        except Exception as e:
            print(f"🔄 Initializing new ML models: {e}")
            self.initialize_models()
    
    def initialize_models(self):
        """Initialize new ML models with default parameters"""
        self.score_predictor = RandomForestRegressor(
            n_estimators=50,
            max_depth=10,
            random_state=42
        )
        self.risk_assessor = RandomForestClassifier(
            n_estimators=30,
            max_depth=8,
            random_state=42
        )
        self.user_clusterer = KMeans(
            n_clusters=4,
            random_state=42
        )
    
    def prepare_features(self, user_data, market_context=None):
        """Prepare features for ML model prediction"""
        features = [
            # Basic demographics
            user_data['age'],
            user_data['monthly_income'],
            user_data['monthly_expenses'],
            
            # Financial ratios
            user_data['housing_cost'] / max(user_data['monthly_income'], 1),
            user_data['total_monthly_debt'] / max(user_data['monthly_income'], 1),
            user_data['monthly_savings'] / max(user_data['monthly_income'], 1),
            user_data['emergency_savings'] / max(user_data['monthly_expenses'], 1),
            user_data['retirement_savings'] / max(user_data['monthly_income'] * 12, 1),
            
            # Derived features
            user_data['age'] ** 2,  # Age squared for non-linear relationships
            np.log(max(user_data['monthly_income'], 1)),  # Log income
            user_data['monthly_savings'] / max(user_data['total_monthly_debt'], 1),  # Savings to debt ratio
        ]
        
        # Add market context features if available
        if market_context and 'market_data' in market_context:
            market_data = market_context['market_data']
            features.extend([
                market_data.get('economic_indicators', {}).get('inflation_rate', 3.0),
                market_data.get('interest_rates', {}).get('fed_funds', 5.0),
                1 if market_data.get('market_sentiment') == 'bullish' else 0,
            ])
        
        return np.array(features).reshape(1, -1)
    
    def predict_financial_trajectory(self, user_data, market_context=None):
        """
        Predict user's financial trajectory and improvement potential
        """
        if len(self.training_data) < 10:
            # Not enough training data yet, return basic predictions
            return self._get_basic_predictions(user_data)
        
        try:
            features = self.prepare_features(user_data, market_context)
            features_scaled = self.scaler.transform(features)
            
            # Predict score improvement potential
            improvement_potential = self.score_predictor.predict(features_scaled)[0]
            
            # Predict optimal risk profile
            risk_profile_idx = self.risk_assessor.predict(features_scaled)[0]
            risk_profiles = ['conservative', 'moderate', 'aggressive']
            optimal_risk_profile = risk_profiles[risk_profile_idx]
            
            # Cluster user for personalized recommendations
            user_cluster = self.user_clusterer.predict(features_scaled)[0]
            
            # Calculate prediction confidence based on training data similarity
            confidence = self._calculate_prediction_confidence(features_scaled)
            
            return {
                'improvement_potential': float(improvement_potential),
                'optimal_risk_profile': optimal_risk_profile,
                'user_cluster': int(user_cluster),
                'confidence': float(confidence),
                'ml_enhanced': True,
                'training_examples': len(self.training_data)
            }
            
        except Exception as e:
            print(f"ML prediction error: {e}")
            return self._get_basic_predictions(user_data)
    
    def _get_basic_predictions(self, user_data):
        """Provide basic predictions when ML models aren't trained yet"""
        # Simple rule-based predictions
        savings_rate = user_data['monthly_savings'] / user_data['monthly_income']
        debt_ratio = user_data['total_monthly_debt'] / user_data['monthly_income']
        
        if savings_rate < 0.1:
            improvement = 15
        elif savings_rate < 0.2:
            improvement = 8
        else:
            improvement = 3
        
        if debt_ratio > 0.3:
            improvement += 10
        
        return {
            'improvement_potential': improvement,
            'optimal_risk_profile': 'moderate',
            'user_cluster': 0,
            'confidence': 0.3,
            'ml_enhanced': False,
            'training_examples': len(self.training_data)
        }
    
    def _calculate_prediction_confidence(self, features_scaled):
        """Calculate prediction confidence based on training data coverage"""
        base_confidence = min(0.9, len(self.training_data) / 100)
        
        # Simple confidence calculation based on data volume
        if len(self.training_data) < 20:
            return 0.4
        elif len(self.training_data) < 50:
            return 0.6
        elif len(self.training_data) < 100:
            return 0.8
        else:
            return 0.9
    
    def learn_from_analysis(self, user_data, analysis_results, user_feedback=None):
        """
        Learn from user analysis to improve future predictions
        """
        learning_example = {
            'timestamp': datetime.now().isoformat(),
            'user_data': user_data,
            'analysis_results': {
                'final_score': analysis_results.get('final_score', 0),
                'risk_profile': analysis_results.get('risk_profile', 'moderate')
            },
            'user_feedback': user_feedback,
            'features': self.prepare_features(user_data).flatten().tolist()
        }
        
        self.training_data.append(learning_example)
        self.save_training_data()
        
        # Retrain models periodically
        if len(self.training_data) % 25 == 0:  # Every 25 examples
            self.retrain_models()
        
        return len(self.training_data)
    
    def retrain_models(self):
        """Retrain ML models with accumulated training data"""
        if len(self.training_data) < 10:
            return
        
        try:
            # Convert training data to DataFrame
            df = pd.DataFrame(self.training_data)
            
            # Prepare features and targets
            X = np.vstack(df['features'].values)
            
            # Create target variables from analysis results
            y_score = []
            y_risk = []
            
            for _, row in df.iterrows():
                # Target 1: Score improvement potential (simulated based on analysis)
                current_score = row['analysis_results']['final_score']
                improvement = min(20, max(0, (100 - current_score) * 0.3))
                y_score.append(improvement)
                
                # Target 2: Risk profile (encoded as 0, 1, 2)
                risk_profile = row['analysis_results']['risk_profile']
                risk_mapping = {'conservative': 0, 'moderate': 1, 'aggressive': 2}
                y_risk.append(risk_mapping.get(risk_profile, 1))
            
            # Scale features
            X_scaled = self.scaler.fit_transform(X)
            
            # Train models
            self.score_predictor.fit(X_scaled, y_score)
            self.risk_assessor.fit(X_scaled, y_risk)
            self.user_clusterer.fit(X_scaled)
            
            # Save trained models
            joblib.dump(self.score_predictor, f'{self.models_dir}/score_predictor.pkl')
            joblib.dump(self.risk_assessor, f'{self.models_dir}/risk_assessor.pkl')
            joblib.dump(self.user_clusterer, f'{self.models_dir}/user_clusterer.pkl')
            joblib.dump(self.scaler, f'{self.models_dir}/scaler.pkl')
            
            print(f"✅ ML models retrained with {len(self.training_data)} examples")
            
        except Exception as e:
            print(f"Model retraining error: {e}")
    
    def get_cluster_insights(self, cluster_id):
        """Get insights about users in a specific cluster"""
        cluster_descriptions = {
            0: "Young professionals starting their career journey",
            1: "Established professionals with growing responsibilities", 
            2: "High-income individuals focused on wealth building",
            3: "Pre-retirement planners optimizing their portfolio"
        }
        
        return {
            'cluster_id': cluster_id,
            'description': cluster_descriptions.get(cluster_id, "General financial profile"),
            'common_characteristics': self._get_cluster_characteristics(cluster_id),
            'recommended_focus': self._get_cluster_focus_areas(cluster_id)
        }
    
    def _get_cluster_characteristics(self, cluster_id):
        """Get common characteristics for a cluster"""
        characteristics = {
            0: ["Early career stage", "Student debt management", "Building emergency fund"],
            1: ["Family responsibilities", "Mortgage management", "College planning"],
            2: ["Wealth accumulation", "Tax optimization", "Diversified investments"],
            3: ["Retirement preparation", "Estate planning", "Risk reduction"]
        }
        return characteristics.get(cluster_id, ["General financial planning"])
    
    def _get_cluster_focus_areas(self, cluster_id):
        """Get recommended focus areas for a cluster"""
        focus_areas = {
            0: "Debt reduction and emergency fund building",
            1: "Education funding and retirement acceleration", 
            2: "Wealth preservation and tax efficiency",
            3: "Income generation and healthcare planning"
        }
        return focus_areas.get(cluster_id, "Comprehensive financial planning")
    
    def load_training_data(self):
        """Load training data from file"""
        try:
            with open(f'{self.data_dir}/training_data.json', 'r') as f:
                return json.load(f)
        except:
            return []
    
    def save_training_data(self):
        """Save training data to file"""
        try:
            with open(f'{self.data_dir}/training_data.json', 'w') as f:
                json.dump(self.training_data, f, indent=2)
        except Exception as e:
            print(f"Error saving training data: {e}")
    
    def get_learning_stats(self):
        """Get statistics about ML learning progress"""
        return {
            'training_examples': len(self.training_data),
            'model_status': 'Trained' if len(self.training_data) >= 10 else 'Learning',
            'last_training': datetime.now().strftime('%Y-%m-%d %H:%M'),
            'prediction_confidence': 'High' if len(self.training_data) >= 50 else 'Medium' if len(self.training_data) >= 20 else 'Low',
            'user_clusters_active': len(set([ex.get('user_cluster', 0) for ex in self.training_data])) if self.training_data else 0
        }