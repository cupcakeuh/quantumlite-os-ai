import numpy as np
from app.core.fuzzy_engine import fuzzy_engine
from app.core.ml_engine import ml_engine
from app.core.probabilistic_engine import prob_engine
from app.core.gpu_engine import gpu_engine
from app.models.schemas import IntegrationScore, AnalysisResponse, XAIExplanation, XAIFeatureImpact

class DecisionEngine:
    def __init__(self):
        # Weights according to mathematical specification
        self.weights = {
            "fuzzy": 0.3,
            "ml": 0.4,
            "prob": 0.3
        }

    def _get_importance_label(self, val: float) -> str:
        if val > 0.6: return "High impact"
        if val > 0.3: return "Moderate indicator"
        return "Low impact"

    def analyze(self, domain: str, features: dict) -> AnalysisResponse:
        # 1. Normalize all inputs to be strictly bounded between 0.0 and 1.0
        normalized_features = {}
        for k, v in features.items():
            # Apply mathematical normalization constraint [0, 1]
            clamped_val = max(0.0, min(1.0, float(v)))
            normalized_features[k] = clamped_val
            
        # Ensure we have precisely 3 core inputs for our updated modular fuzzy engine
        vals = sorted(list(normalized_features.values()), reverse=True)
        while len(vals) < 3:
            vals.append(0.0)
        f1, f2, f3 = vals[0], vals[1], vals[2]
        
        # 2. Compute the Mathematical Scores
        
        # F: Fuzzy logic inference based on rules
        f_score = fuzzy_engine.evaluate(f1, f2, f3)
        f_score = max(0.0, min(1.0, float(f_score)))
        
        # M: Machine Learning predictive heuristic
        m_score = ml_engine.predict(normalized_features)
        m_score = max(0.0, min(1.0, float(m_score)))
        
        # P: Probabilistic Multi-State Simulation
        base_prob = (f_score + m_score) / 2.0
        p_score = prob_engine.simulate(base_probability=base_prob)
        p_score = max(0.0, min(1.0, float(p_score)))
        
        # 3. GPU Acceleration (Process validation and timing extraction)
        # Using GPU to perform parallel permutations of probability
        states = np.random.normal(loc=p_score, scale=0.1, size=100000).astype(np.float64)
        g_score, gpu_time_ms = gpu_engine.accelerate(states)
        g_score = max(0.0, min(1.0, float(g_score)))
        
        # 4. Final Score Model
        final_score = (
            (self.weights["fuzzy"] * f_score) + 
            (self.weights["ml"] * m_score) + 
            (self.weights["prob"] * p_score)
        )
        
        # 5. Confidence Matrix Model
        # Average mathematical confidence across computational models
        confidence = (f_score + m_score + p_score) / 3.0
        
        # 6. Evaluation Risk Threshold
        if final_score >= 0.8:
            rec = "CRITICAL ACTION REQUIRED (BLOCK)"
        elif final_score >= 0.6:
            rec = "HIGH RISK (STRONG VERIFY)"
        elif final_score >= 0.4:
            rec = "MODERATE RISK (VERIFY)"
        else:
            rec = "SAFE (ALLOW)"

        # XAI Generation
        
        # Marginal module impacts purely dependent on ML engine and basic features
        ml_impacts = ml_engine.explain(normalized_features)
        
        # We calculate the feature contribution to the overall heuristic score
        feature_contributions = []
        for feature, val in normalized_features.items():
            impact = ml_impacts.get(feature, 0.0) * self.weights["ml"] 
            # Plus an approximated uniform slice of the heuristic
            impact += val * 0.3 * (self.weights["fuzzy"] + self.weights["prob"])
            
            feature_contributions.append(XAIFeatureImpact(
                feature=feature,
                impact=float(impact),
                importance=self._get_importance_label(val)
            ))
            
        feature_contributions.sort(key=lambda x: x.impact, reverse=True)
        top_feature = feature_contributions[0].feature if feature_contributions else "combinations"
        
        # Generate Reason
        reason = f"Risk evaluated primarily due to {top_feature.replace('_', ' ')}."
        if m_score > 0.8:
            reason = f"Multiple high-risk indicators detected with strong model agreement."
        elif final_score > 0.6:
            reason = f"High risk detected driven by {top_feature.replace('_', ' ')} and combined heuristic indicators."
            
        # Confidence Explain
        variance = np.var([f_score, m_score, p_score])
        if confidence >= 0.8:
            if variance < 0.05:
                confidence_exp = "High confidence due to strong agreement across Fuzzy, ML, and Probabilistic modules."
            else:
                confidence_exp = "Strong model indicator levels, though relative modules vary slightly in severity."
        elif confidence >= 0.5:
            confidence_exp = "Moderate confidence. Modules show some diverging risk assessments."
        else:
            confidence_exp = "Low confidence. Risk features are weak or models disagree significantly."

        xai = XAIExplanation(
            decision_reason=reason,
            confidence_explanation=confidence_exp,
            feature_contributions=feature_contributions,
            module_contributions={
                "fuzzy_logic": float(f_score * self.weights["fuzzy"]),
                "machine_learning": float(m_score * self.weights["ml"]),
                "probabilistic_simulation": float(p_score * self.weights["prob"])
            }
        )

        return AnalysisResponse(
            decision_score=final_score,
            factors=IntegrationScore(
                fuzzy=f_score,
                ml=m_score,
                prob=p_score,
                gpu=g_score
            ),
            recommendation=rec,
            confidence=confidence,
            gpu_acceleration_ms=gpu_time_ms,
            xai_explanation=xai
        )

decision_engine = DecisionEngine()
