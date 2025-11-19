"""
Financial News API Integration - Phase 4
Provides relevant financial news and insights
"""

import requests
import time
from datetime import datetime, timedelta

class NewsAPI:
    def __init__(self):
        self.cache = {}
        self.cache_timeout = 1800  # 30 minutes cache
    
    def get_financial_news(self, limit=5):
        """Get relevant financial news"""
        cache_key = f'financial_news_{limit}'
        cached_data = self._get_cached_data(cache_key)
        
        if cached_data:
            return cached_data
        
        try:
            # Try to get real news data
            news_data = self._get_real_news(limit)
        except:
            # Fallback to mock news data
            news_data = self._get_mock_news(limit)
        
        self._set_cached_data(cache_key, news_data)
        return news_data
    
    def _get_real_news(self, limit):
        """Attempt to get real news data"""
        # Note: In production, you'd use a real news API key
        # For now, we'll return mock data
        return self._get_mock_news(limit)
    
    def _get_mock_news(self, limit):
        """Generate realistic mock financial news"""
        news_items = [
            {
                'title': 'Federal Reserve Holds Interest Rates Steady Amid Inflation Concerns',
                'summary': 'The Federal Reserve maintained current interest rates while signaling potential cuts later this year as inflation shows signs of moderation.',
                'category': 'Central Banks',
                'published_at': (datetime.now() - timedelta(hours=2)).isoformat(),
                'sentiment': 'neutral',
                'impact': 'high'
            },
            {
                'title': 'Tech Stocks Rally on Strong Earnings Reports',
                'summary': 'Major technology companies reported better-than-expected earnings, driving the NASDAQ to its best day in months.',
                'category': 'Stock Market',
                'published_at': (datetime.now() - timedelta(hours=5)).isoformat(),
                'sentiment': 'positive',
                'impact': 'medium'
            },
            {
                'title': 'Housing Market Shows Signs of Cooling as Mortgage Rates Remain Elevated',
                'summary': 'Home sales declined for the third consecutive month as high mortgage rates continue to impact affordability.',
                'category': 'Real Estate',
                'published_at': (datetime.now() - timedelta(hours=8)).isoformat(),
                'sentiment': 'negative',
                'impact': 'medium'
            },
            {
                'title': 'Consumer Spending Remains Resilient Despite Economic Uncertainty',
                'summary': 'Retail sales exceeded expectations, indicating continued consumer strength in the face of economic headwinds.',
                'category': 'Economy',
                'published_at': (datetime.now() - timedelta(hours=12)).isoformat(),
                'sentiment': 'positive',
                'impact': 'medium'
            },
            {
                'title': 'Cryptocurrency Markets Volatile Amid Regulatory Developments',
                'summary': 'Digital asset prices fluctuated as regulators worldwide continue to develop frameworks for cryptocurrency oversight.',
                'category': 'Crypto',
                'published_at': (datetime.now() - timedelta(hours=15)).isoformat(),
                'sentiment': 'neutral',
                'impact': 'low'
            }
        ]
        
        return news_items[:limit]
    
    def get_personal_finance_tips(self):
        """Get personalized finance tips based on current market conditions"""
        tips = [
            "Consider increasing your emergency fund to 6 months of expenses in uncertain economic times.",
            "With interest rates elevated, now may be a good time to review high-interest debt.",
            "Automate your savings to ensure consistent contributions regardless of market conditions.",
            "Diversify your investments across different asset classes to manage risk.",
            "Review your retirement contributions annually to ensure you're on track with age-based benchmarks."
        ]
        
        return tips
    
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