"""
Market Data API Integration - Phase 4
Provides real-time financial market data
"""

import requests
import os
from datetime import datetime
import time

class MarketDataAPI:
    def __init__(self):
        # In a real application, you'd use actual API keys
        # For now, we'll use mock data with some real endpoints
        self.cache = {}
        self.cache_timeout = 3600  # 1 hour cache
    
    def get_market_summary(self):
        """Get overall market summary with key indicators"""
        cache_key = 'market_summary'
        cached_data = self._get_cached_data(cache_key)
        
        if cached_data:
            return cached_data
        
        try:
            # Try to get real data from free financial APIs
            market_data = self._get_real_market_data()
        except:
            # Fallback to realistic mock data
            market_data = self._get_mock_market_data()
        
        self._set_cached_data(cache_key, market_data)
        return market_data
    
    def _get_real_market_data(self):
        """Attempt to get real market data from free APIs"""
        market_data = {}
        
        try:
            # Get S&P 500 data from Alpha Vantage (free tier)
            response = requests.get(
                'https://www.alphavantage.co/query',
                params={
                    'function': 'GLOBAL_QUOTE',
                    'symbol': 'SPY',
                    'apikey': 'demo'  # Using demo key for testing
                },
                timeout=5
            )
            
            if response.status_code == 200:
                data = response.json()
                if 'Global Quote' in data:
                    quote = data['Global Quote']
                    market_data['sp500'] = {
                        'price': float(quote.get('05. price', 0)),
                        'change': float(quote.get('09. change', 0)),
                        'change_percent': float(quote.get('10. change percent', '0%').rstrip('%'))
                    }
        except:
            pass  # Fall back to mock data
        
        # If we didn't get real data, use mock
        if not market_data.get('sp500'):
            market_data.update(self._get_mock_market_data())
        
        return market_data
    
    def _get_mock_market_data(self):
        """Generate realistic mock market data"""
        import random
        
        # Base values with some randomness
        base_sp500 = 4500 + random.uniform(-100, 100)
        change_percent = random.uniform(-2, 2)
        change_amount = base_sp500 * (change_percent / 100)
        
        return {
            'sp500': {
                'price': round(base_sp500, 2),
                'change': round(change_amount, 2),
                'change_percent': round(change_percent, 2),
                'name': 'S&P 500',
                'symbol': 'SPY'
            },
            'interest_rates': {
                'fed_funds': 5.25 + random.uniform(-0.25, 0.25),
                'mortgage_30y': 6.75 + random.uniform(-0.5, 0.5),
                'savings_apy': 4.5 + random.uniform(-0.5, 0.5)
            },
            'economic_indicators': {
                'inflation_rate': 3.2 + random.uniform(-0.5, 0.5),
                'unemployment_rate': 3.8 + random.uniform(-0.3, 0.3),
                'gdp_growth': 2.1 + random.uniform(-0.5, 0.5)
            },
            'market_sentiment': self._get_market_sentiment(change_percent),
            'last_updated': datetime.now().isoformat(),
            'data_source': 'simulated'
        }
    
    def _get_market_sentiment(self, change_percent):
        """Determine market sentiment based on performance"""
        if change_percent > 1:
            return 'bullish'
        elif change_percent < -1:
            return 'bearish'
        else:
            return 'neutral'
    
    def get_interest_rates(self):
        """Get current interest rate environment"""
        market_data = self.get_market_summary()
        return market_data.get('interest_rates', {})
    
    def get_economic_indicators(self):
        """Get key economic indicators"""
        market_data = self.get_market_summary()
        return market_data.get('economic_indicators', {})
    
    def get_investment_recommendations(self, risk_profile='moderate'):
        """Get investment recommendations based on risk profile"""
        market_data = self.get_market_summary()
        
        recommendations = {
            'conservative': [
                {
                    'type': 'High-Yield Savings',
                    'description': 'FDIC-insured savings accounts',
                    'current_rate': market_data['interest_rates']['savings_apy'],
                    'risk': 'Very Low'
                },
                {
                    'type': 'Treasury Bonds',
                    'description': 'US Government bonds',
                    'current_rate': 4.8,
                    'risk': 'Low'
                }
            ],
            'moderate': [
                {
                    'type': 'S&P 500 ETF',
                    'description': 'Broad market index fund',
                    'current_price': market_data['sp500']['price'],
                    'performance': market_data['sp500']['change_percent'],
                    'risk': 'Medium'
                },
                {
                    'type': 'Dividend Stocks',
                    'description': 'Blue-chip dividend payers',
                    'current_yield': 3.2,
                    'risk': 'Medium'
                }
            ],
            'aggressive': [
                {
                    'type': 'Growth Stocks',
                    'description': 'High-growth technology companies',
                    'risk': 'High',
                    'potential_return': '15-25%'
                },
                {
                    'type': 'Sector ETFs',
                    'description': 'Focused technology and innovation',
                    'risk': 'High',
                    'potential_return': '12-20%'
                }
            ]
        }
        
        return recommendations.get(risk_profile, recommendations['moderate'])
    
    def _get_cached_data(self, key):
        """Get data from cache if not expired"""
        if key in self.cache:
            data, timestamp = self.cache[key]
            if time.time() - timestamp < self.cache_timeout:
                return data
        return None
    
    def _set_cached_data(self, key, data):
        """Store data in cache with timestamp"""
        self.cache[key] = (data, time.time())