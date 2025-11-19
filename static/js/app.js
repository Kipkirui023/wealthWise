// WealthWise AI - Interactive Features

class WealthWiseUI {
    constructor() {
        this.init();
    }

    init() {
        this.setupEventListeners();
        this.setupRealTimeCalculations();
        this.setupAnimations();
    }

    setupEventListeners() {
        // Form submission handling
        const forms = document.querySelectorAll('form');
        forms.forEach(form => {
            form.addEventListener('submit', this.handleFormSubmit.bind(this));
        });

        // Real-time input validation
        const numberInputs = document.querySelectorAll('input[type="number"]');
        numberInputs.forEach(input => {
            input.addEventListener('input', this.validateNumberInput.bind(this));
            input.addEventListener('blur', this.formatNumberInput.bind(this));
        });

        // Back to top functionality
        this.setupBackToTop();
    }

    setupRealTimeCalculations() {
        const financialInputs = document.querySelectorAll('#monthly_income, #monthly_expenses, #monthly_savings, #total_monthly_debt');
        
        financialInputs.forEach(input => {
            input.addEventListener('input', this.debounce(() => {
                this.updateLiveMetrics();
            }, 300));
        });
    }

    updateLiveMetrics() {
        try {
            const income = parseFloat(document.getElementById('monthly_income')?.value) || 0;
            const expenses = parseFloat(document.getElementById('monthly_expenses')?.value) || 0;
            const savings = parseFloat(document.getElementById('monthly_savings')?.value) || 0;
            const debt = parseFloat(document.getElementById('total_monthly_debt')?.value) || 0;

            if (income > 0) {
                const metrics = {
                    debtRatio: (debt / income) * 100,
                    savingsRate: (savings / income) * 100,
                    emergencyFund: this.calculateEmergencyFund(),
                    housingRatio: this.calculateHousingRatio()
                };

                this.displayLiveMetrics(metrics);
            }
        } catch (error) {
            console.log('Live metrics update skipped:', error);
        }
    }

    calculateEmergencyFund() {
        const savings = parseFloat(document.getElementById('emergency_savings')?.value) || 0;
        const expenses = parseFloat(document.getElementById('monthly_expenses')?.value) || 1;
        return savings / expenses;
    }

    calculateHousingRatio() {
        const housing = parseFloat(document.getElementById('housing_cost')?.value) || 0;
        const income = parseFloat(document.getElementById('monthly_income')?.value) || 1;
        return (housing / income) * 100;
    }

    displayLiveMetrics(metrics) {
        // Create or update live metrics display
        let liveMetrics = document.getElementById('live-metrics');
        
        if (!liveMetrics) {
            liveMetrics = document.createElement('div');
            liveMetrics.id = 'live-metrics';
            liveMetrics.className = 'live-metrics';
            document.querySelector('.analysis-form').prepend(liveMetrics);
        }

        liveMetrics.innerHTML = `
            <div class="live-metrics-grid">
                <div class="live-metric">
                    <span class="metric-label">Debt Ratio:</span>
                    <span class="metric-value ${metrics.debtRatio > 36 ? 'poor' : 'good'}">
                        ${metrics.debtRatio.toFixed(1)}%
                    </span>
                </div>
                <div class="live-metric">
                    <span class="metric-label">Savings Rate:</span>
                    <span class="metric-value ${metrics.savingsRate < 15 ? 'poor' : 'good'}">
                        ${metrics.savingsRate.toFixed(1)}%
                    </span>
                </div>
                <div class="live-metric">
                    <span class="metric-label">Emergency Fund:</span>
                    <span class="metric-value ${metrics.emergencyFund < 3 ? 'poor' : 'good'}">
                        ${metrics.emergencyFund.toFixed(1)} months
                    </span>
                </div>
            </div>
        `;
    }

    async handleFormSubmit(event) {
        const form = event.target;
        const submitButton = form.querySelector('button[type="submit"]');
        
        if (submitButton) {
            // Show loading state
            const originalText = submitButton.innerHTML;
            submitButton.innerHTML = `
                <div class="loading-spinner"></div>
                Analyzing Your Finances...
            `;
            submitButton.disabled = true;

            // Add loading class to form
            form.classList.add('loading');

            // Re-enable after timeout (fallback)
            setTimeout(() => {
                submitButton.innerHTML = originalText;
                submitButton.disabled = false;
                form.classList.remove('loading');
            }, 10000);
        }
    }

    validateNumberInput(event) {
        const input = event.target;
        const value = parseFloat(input.value);
        
        if (value < 0) {
            input.value = 0;
        }
        
        // Add visual feedback
        if (input.value && value > 0) {
            input.classList.add('valid');
        } else {
            input.classList.remove('valid');
        }
    }

    formatNumberInput(event) {
        const input = event.target;
        if (input.value) {
            const value = parseFloat(input.value);
            input.value = value.toLocaleString();
        }
    }

    setupBackToTop() {
        const backToTop = document.createElement('button');
        backToTop.innerHTML = '↑';
        backToTop.className = 'back-to-top';
        backToTop.style.cssText = `
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: var(--primary);
            color: white;
            border: none;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            font-size: 1.5rem;
            cursor: pointer;
            opacity: 0;
            transition: opacity 0.3s, transform 0.3s;
            z-index: 1000;
        `;

        document.body.appendChild(backToTop);

        window.addEventListener('scroll', () => {
            if (window.pageYOffset > 300) {
                backToTop.style.opacity = '1';
                backToTop.style.transform = 'scale(1)';
            } else {
                backToTop.style.opacity = '0';
                backToTop.style.transform = 'scale(0)';
            }
        });

        backToTop.addEventListener('click', () => {
            window.scrollTo({ top: 0, behavior: 'smooth' });
        });
    }

    setupAnimations() {
        // Add animation classes to elements
        const animatedElements = document.querySelectorAll('.feature-card, .metric-card, .recommendation');
        
        animatedElements.forEach((element, index) => {
            element.style.animationDelay = `${index * 0.1}s`;
            element.classList.add('fade-in');
        });

        // Intersection Observer for scroll animations
        if ('IntersectionObserver' in window) {
            const observer = new IntersectionObserver((entries) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('slide-up');
                    }
                });
            }, { threshold: 0.1 });

            document.querySelectorAll('.form-section, .score-section, .metrics-section').forEach(section => {
                observer.observe(section);
            });
        }
    }

    // Utility function for debouncing
    debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
}

// Initialize when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    window.wealthWiseUI = new WealthWiseUI();
});

// Utility functions for financial calculations
const FinancialUtils = {
    formatCurrency: (amount) => {
        return new Intl.NumberFormat('en-US', {
            style: 'currency',
            currency: 'USD'
        }).format(amount);
    },

    formatPercentage: (value) => {
        return new Intl.NumberFormat('en-US', {
            style: 'percent',
            minimumFractionDigits: 1,
            maximumFractionDigits: 1
        }).format(value / 100);
    },

    calculateRetirementReadiness: (age, retirementSavings, annualIncome) => {
        const benchmarks = {
            '20-29': 0.5,   // 0.5x annual salary
            '30-39': 1.0,   // 1x annual salary  
            '40-49': 3.0,   // 3x annual salary
            '50-59': 6.0,   // 6x annual salary
            '60+': 8.0      // 8x annual salary
        };
        
        let ageGroup = '20-29';
        if (age >= 60) ageGroup = '60+';
        else if (age >= 50) ageGroup = '50-59';
        else if (age >= 40) ageGroup = '40-49';
        else if (age >= 30) ageGroup = '30-39';
        
        const benchmark = benchmarks[ageGroup];
        const target = annualIncome * benchmark;
        const progress = (retirementSavings / target) * 100;
        
        return {
            progress: Math.min(progress, 100),
            target: target,
            benchmark: benchmark,
            ageGroup: ageGroup
        };
    }
};

// Make utils available globally
window.FinancialUtils = FinancialUtils;