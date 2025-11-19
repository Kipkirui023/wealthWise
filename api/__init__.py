"""
API Manager - Phase 4
Coordinates all external API integrations
"""

from .market_data import MarketDataAPI
from .news_api import NewsAPI

class APIManager:
    def __init__(self):
        self.market_data = MarketDataAPI()
        self.news = NewsAPI()
    
    def get_market_context(self):
        """Get comprehensive market context for financial analysis"""
        market_summary = self.market_data.get_market_summary()
        financial_news = self.news.get_financial_news(3)
        finance_tips = self.news.get_personal_finance_tips()
        
        return {
            'market_data': market_summary,
            'financial_news': financial_news,
            'finance_tips': finance_tips,
            'last_updated': market_summary.get('last_updated')
        }
    
    def enhance_recommendations(self, base_recommendations, user_data, market_context):
        """Enhance base recommendations with market context"""
        enhanced_recommendations = base_recommendations.copy()
        
        # Add market-aware recommendations
        market_sentiment = market_context['market_data'].get('market_sentiment', 'neutral')
        interest_rates = market_context['market_data'].get('interest_rates', {})
        
        # Add interest rate context recommendations
        if interest_rates.get('savings_apy', 0) > 4.0:
            enhanced_recommendations.append({
                'category': 'market_opportunity',
                'message': '💰 High-Yield Savings Opportunity',
                'severity': 'good',
                'explanation': f"Current savings account rates are at {interest_rates['savings_apy']}% APY - consider moving emergency funds to high-yield accounts.",
                'score_impact': 3,
                'market_aware': True
            })
        
        # Add market sentiment based recommendations
        if market_sentiment == 'bearish':
            enhanced_recommendations.append({
                'category': 'market_context',
                'message': '📉 Market Volatility Alert',
                'severity': 'medium',
                'explanation': 'Current market sentiment is bearish. Consider defensive positioning and ensure your emergency fund is adequate.',
                'score_impact': 2,
                'market_aware': True
            })
        
        # Add news-based insights
        if market_context['financial_news']:
            latest_news = market_context['financial_news'][0]
            if latest_news['impact'] == 'high':
                enhanced_recommendations.append({
                    'category': 'news_insight',
                    'message': '📰 Important Market Development',
                    'severity': 'medium',
                    'explanation': f"{latest_news['title']} - Monitor how this affects your financial planning.",
                    'score_impact': 1,
                    'market_aware': True
                })
        
        return enhanced_recommendations
    
    def get_investment_ideas(self, risk_profile='moderate'):
        """Get investment ideas based on risk profile and market conditions"""
        return self.market_data.get_investment_recommendations(risk_profile)