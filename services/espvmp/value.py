class ValueRealizationEngine:
    """
    ESPVMP Module 5: Value Realization
    Maps trailing KPIs and OKRs to projects, verifying that they deliver measurable outcomes.
    """
    
    @staticmethod
    def evaluate_project_roi(expected_roi: float, actual_revenue_gain: float) -> dict:
        """Calculates value leakage or surplus post-launch."""
        variance = actual_revenue_gain - expected_roi
        return {
            "status": "EXCEEDED" if variance >= 0 else "UNDERPERFORMING",
            "variance": variance
        }
