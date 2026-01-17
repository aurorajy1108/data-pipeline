"""Analysis module - stub."""

class AnalysisResult:
    def __init__(self):
        self.total_revenue = 0
        self.total_orders = 0
        self.average_order_value = 0
        self.top_products = []
        self.monthly_trends = {}
        self.summary_stats = {}


class SalesAnalyzer:
    """Stub analyzer."""
    
    def analyze(self, df):
        return AnalysisResult()
