import numpy as np

class MLEngine:
    def __init__(self):
        # A simulated ML prediction. In a real scenario, this would load a pre-trained scikit-learn or PyTorch model.
        pass

    def predict(self, features: dict) -> float:
        # Simple simulated prediction based on feature weights
        values = list(features.values())
        if not values:
            return 0.5
        # Simulate a slight non-linear model evaluation
        weighted_sum = sum(v * (1.1 ** i) for i, v in enumerate(values))
        max_possible = sum(1.0 * (1.1 ** i) for i in range(len(values)))
        normalized = weighted_sum / max_possible if max_possible > 0 else 0
        
        # Add a bit of non-linearity typical of a generic baseline ML model
        prediction = 1.0 / (1.0 + np.exp(-10 * (normalized - 0.5)))
        return float(prediction)

    def explain(self, features: dict) -> dict:
        # Provide SHAP-like marginal contributions logic for explainability
        base_pred = self.predict({k: 0.0 for k in features.keys()})
        actual_pred = self.predict(features)
        
        contributions = {}
        for k, v in features.items():
            lo_features = features.copy()
            lo_features[k] = 0.0
            lo_pred = self.predict(lo_features)
            contributions[k] = actual_pred - lo_pred
            
        # Normalize contributions to sum to actual_pred - base_pred
        total_contrib = sum(contributions.values())
        if total_contrib > 0:
            scale = (actual_pred - base_pred) / total_contrib
            for k in contributions:
                contributions[k] *= scale
                
        return contributions

ml_engine = MLEngine()
