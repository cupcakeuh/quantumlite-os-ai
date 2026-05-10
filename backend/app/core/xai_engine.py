import numpy as np

class XAIEngine:
    def explain_decision(self, features: dict, f_score: float, m_score: float, p_score: float, final_score: float, confidence: float, ml_contributions: dict) -> dict:
        """
        Generates a transparent Explainable AI (XAI) output determining the exact contribution of each feature and module.
        All values are derived purely mathematically without random assignments.
        """
        # Calculate feature contributions mathematically based on ML leave-one-out and heuristic proportions
        contributions = {}
        for feature, val in features.items():
            impact = ml_contributions.get(feature, 0.0) * 0.4 
            impact += val * 0.3 * (0.3 + 0.3) # fuzzy & prob weights proportionality
            contributions[feature] = impact
            
        # Normalize contributions to percentages (100% total)
        total_impact = sum(contributions.values())
        if total_impact > 0:
            for k in contributions:
                contributions[k] = (contributions[k] / total_impact) * 100.0
                
        # Top Factor Identification
        sorted_factors = sorted(contributions.items(), key=lambda x: x[1], reverse=True)
        top_factor_name = sorted_factors[0][0] if sorted_factors else "None"
        top_factor_val = features.get(top_factor_name, 0.0)
        
        # Decision Explanation Generator
        if final_score >= 0.6:
            reason = f"High risk detected due to {top_factor_name.replace('_', ' ')} ({top_factor_val:.2f})"
            if m_score >= 0.8:
                reason += f" and strong ML prediction ({m_score*100:.0f}%)."
            else:
                reason += "."
        elif final_score >= 0.4:
            reason = f"Moderate risk detected primarily driven by {top_factor_name.replace('_', ' ')} ({top_factor_val:.2f})."
        else:
            reason = "System evaluated as safe. No significant risk indicators detected."
            
        # Confidence Explanation
        variance = np.var([f_score, m_score, p_score])
        if confidence >= 0.8:
            if variance < 0.05:
                conf_reason = "High confidence: strong agreement across Fuzzy, ML, and Probabilistic modules."
            else:
                conf_reason = "High confidence: strong aggregate score, though modules slightly vary in severity."
        elif confidence >= 0.5:
            conf_reason = "Moderate confidence: modules show some diverging risk assessments."
        else:
            conf_reason = "Low confidence: risk features are weak or models disagree significantly."
            
        return {
            "final_risk_pct": final_score * 100.0,
            "confidence_pct": confidence * 100.0,
            "top_factor": top_factor_name,
            "feature_contributions": contributions,
            "module_contributions_pct": {
                "fuzzy_logic": (f_score * 0.3 / final_score) * 100 if final_score > 0 else 0,
                "machine_learning": (m_score * 0.4 / final_score) * 100 if final_score > 0 else 0,
                "probabilistic_simulation": (p_score * 0.3 / final_score) * 100 if final_score > 0 else 0,
            },
            "explanation": reason,
            "confidence_reason": conf_reason
        }

xai_engine = XAIEngine()
