"""
Financial Rules Engine - Phase 2
Contains all the financial health assessment rules
"""

class FinancialRules:
    def __init__(self):
        self.rules = {
            "emergency_fund": {
                "description": "Emergency savings adequacy",
                "weight": 0.25,
                "rules": [
                    {
                        "condition": lambda data: data['emergency_savings'] < (3 * data['monthly_expenses']),
                        "score_impact": -20,
                        "recommendation": "🚨 PRIORITY: Build emergency fund to cover 3-6 months of expenses",
                        "severity": "high",
                        "explanation": lambda data: f"Your emergency savings (${data['emergency_savings']:,.0f}) should cover 3-6 months of expenses (${data['monthly_expenses']:,.0f} × 3 = ${3 * data['monthly_expenses']:,.0f})"
                    },
                    {
                        "condition": lambda data: data['emergency_savings'] >= (3 * data['monthly_expenses']) and data['emergency_savings'] < (6 * data['monthly_expenses']),
                        "score_impact": 0,
                        "recommendation": "✅ Good! Consider building to 6 months for extra security",
                        "severity": "good",
                        "explanation": lambda data: f"Your emergency fund covers {(data['emergency_savings'] / data['monthly_expenses']):.1f} months of expenses - within recommended 3-6 month range"
                    },
                    {
                        "condition": lambda data: data['emergency_savings'] >= (6 * data['monthly_expenses']),
                        "score_impact": 15,
                        "recommendation": "🎉 Excellent! Your emergency fund is robust",
                        "severity": "excellent",
                        "explanation": lambda data: f"Your emergency fund covers {(data['emergency_savings'] / data['monthly_expenses']):.1f} months - excellent financial security!"
                    }
                ]
            },
            
            "debt_management": {
                "description": "Debt burden assessment",
                "weight": 0.25,
                "rules": [
                    {
                        "condition": lambda data: (data['total_monthly_debt'] / data['monthly_income']) > 0.40,
                        "score_impact": -25,
                        "recommendation": "🚨 CRITICAL: Your debt burden is very high! Focus on debt reduction immediately",
                        "severity": "critical",
                        "explanation": lambda data: f"Your debt-to-income ratio is {(data['total_monthly_debt'] / data['monthly_income']):.1%} (should be < 36%)"
                    },
                    {
                        "condition": lambda data: (data['total_monthly_debt'] / data['monthly_income']) > 0.36 and (data['total_monthly_debt'] / data['monthly_income']) <= 0.40,
                        "score_impact": -15,
                        "recommendation": "⚠️ High debt burden! Focus on debt reduction strategies",
                        "severity": "high",
                        "explanation": lambda data: f"Your debt-to-income ratio is {(data['total_monthly_debt'] / data['monthly_income']):.1%} (should be < 36%)"
                    },
                    {
                        "condition": lambda data: (data['total_monthly_debt'] / data['monthly_income']) > 0.20 and (data['total_monthly_debt'] / data['monthly_income']) <= 0.36,
                        "score_impact": -5,
                        "recommendation": "ℹ️ Manageable debt level, but keep monitoring",
                        "severity": "medium",
                        "explanation": lambda data: f"Your debt-to-income ratio is {(data['total_monthly_debt'] / data['monthly_income']):.1%} - close to recommended 36% maximum"
                    },
                    {
                        "condition": lambda data: (data['total_monthly_debt'] / data['monthly_income']) <= 0.20,
                        "score_impact": 15,
                        "recommendation": "✅ Excellent debt management!",
                        "severity": "excellent",
                        "explanation": lambda data: f"Your debt-to-income ratio is {(data['total_monthly_debt'] / data['monthly_income']):.1%} - well below the 36% guideline!"
                    }
                ]
            },
            
            "housing_affordability": {
                "description": "Housing cost assessment",
                "weight": 0.15,
                "rules": [
                    {
                        "condition": lambda data: (data['housing_cost'] / data['monthly_income']) > 0.35,
                        "score_impact": -15,
                        "recommendation": "🏠 Housing cost is too high! Consider downsizing or increasing income",
                        "severity": "high",
                        "explanation": lambda data: f"Your housing cost (${data['housing_cost']:,.0f}) is {(data['housing_cost'] / data['monthly_income']):.1%} of income (recommended: < 30%)"
                    },
                    {
                        "condition": lambda data: (data['housing_cost'] / data['monthly_income']) > 0.30 and (data['housing_cost'] / data['monthly_income']) <= 0.35,
                        "score_impact": -5,
                        "recommendation": "🏠 Housing cost is slightly high. Monitor this closely",
                        "severity": "medium",
                        "explanation": lambda data: f"Your housing cost (${data['housing_cost']:,.0f}) is {(data['housing_cost'] / data['monthly_income']):.1%} of income (recommended: < 30%)"
                    },
                    {
                        "condition": lambda data: (data['housing_cost'] / data['monthly_income']) <= 0.30,
                        "score_impact": 10,
                        "recommendation": "✅ Housing costs are within healthy range",
                        "severity": "good",
                        "explanation": lambda data: f"Your housing cost (${data['housing_cost']:,.0f}) is {(data['housing_cost'] / data['monthly_income']):.1%} of income - within recommended 30% guideline"
                    }
                ]
            },
            
            "savings_rate": {
                "description": "Savings habit assessment",
                "weight": 0.20,
                "rules": [
                    {
                        "condition": lambda data: (data['monthly_savings'] / data['monthly_income']) < 0.05,
                        "score_impact": -15,
                        "recommendation": "💸 Very low savings rate! Aim to save at least 10-20% of income",
                        "severity": "high",
                        "explanation": lambda data: f"Your savings rate is {(data['monthly_savings'] / data['monthly_income']):.1%} (recommended: 20% for financial freedom)"
                    },
                    {
                        "condition": lambda data: (data['monthly_savings'] / data['monthly_income']) >= 0.05 and (data['monthly_savings'] / data['monthly_income']) < 0.10,
                        "score_impact": -8,
                        "recommendation": "💸 Low savings rate. Work toward saving 15-20% of income",
                        "severity": "medium",
                        "explanation": lambda data: f"Your savings rate is {(data['monthly_savings'] / data['monthly_income']):.1%} (recommended: 20% for financial freedom)"
                    },
                    {
                        "condition": lambda data: (data['monthly_savings'] / data['monthly_income']) >= 0.10 and (data['monthly_savings'] / data['monthly_income']) < 0.20,
                        "score_impact": 5,
                        "recommendation": "✅ Good savings habit. Try to reach 20%",
                        "severity": "good",
                        "explanation": lambda data: f"Your savings rate is {(data['monthly_savings'] / data['monthly_income']):.1%} - good progress toward the 20% goal"
                    },
                    {
                        "condition": lambda data: (data['monthly_savings'] / data['monthly_income']) >= 0.20,
                        "score_impact": 15,
                        "recommendation": "🎉 Outstanding savings rate! You're building wealth effectively",
                        "severity": "excellent",
                        "explanation": lambda data: f"Your savings rate is {(data['monthly_savings'] / data['monthly_income']):.1%} - excellent wealth-building habit!"
                    }
                ]
            },
            
            "retirement_planning": {
                "description": "Retirement savings assessment",
                "weight": 0.15,
                "rules": [
                    {
                        "condition": lambda data: data['age'] < 30 and data['retirement_savings'] < (0.5 * data['monthly_income'] * 12),
                        "score_impact": -8,
                        "recommendation": "💰 Start retirement savings now! Aim to have 1x annual salary by age 30",
                        "severity": "medium",
                        "explanation": lambda data: f"You have ${data['retirement_savings']:,.0f} saved (recommended: ${0.5 * data['monthly_income'] * 12:,.0f} by age {data['age']})"
                    },
                    {
                        "condition": lambda data: data['age'] >= 30 and data['age'] < 40 and data['retirement_savings'] < (1 * data['monthly_income'] * 12),
                        "score_impact": -12,
                        "recommendation": "💰 Boost retirement contributions to catch up to age-based benchmarks",
                        "severity": "high",
                        "explanation": lambda data: f"You have ${data['retirement_savings']:,.0f} saved (recommended: ${1 * data['monthly_income'] * 12:,.0f} by age {data['age']})"
                    },
                    {
                        "condition": lambda data: data['age'] >= 40 and data['retirement_savings'] < (3 * data['monthly_income'] * 12),
                        "score_impact": -15,
                        "recommendation": "💰 Significant retirement savings gap. Consider increasing contributions",
                        "severity": "high",
                        "explanation": lambda data: f"You have ${data['retirement_savings']:,.0f} saved (recommended: ${3 * data['monthly_income'] * 12:,.0f} by age {data['age']})"
                    },
                    {
                        "condition": lambda data: data['retirement_savings'] >= self._get_retirement_benchmark(data['age']) * data['monthly_income'] * 12,
                        "score_impact": 12,
                        "recommendation": "✅ Excellent retirement planning! You're on track for retirement",
                        "severity": "excellent",
                        "explanation": lambda data: f"You have ${data['retirement_savings']:,.0f} saved - meeting age {data['age']} benchmark!"
                    }
                ]
            }
        }
    
    def _get_retirement_benchmark(self, age):
        """Get retirement savings benchmark based on age"""
        if age < 30:
            return 0.5  # 0.5x annual salary
        elif age < 40:
            return 1.0  # 1x annual salary
        elif age < 50:
            return 3.0  # 3x annual salary
        elif age < 60:
            return 6.0  # 6x annual salary
        else:
            return 8.0  # 8x annual salary