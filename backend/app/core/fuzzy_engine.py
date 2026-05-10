class FuzzyEngine:
    def __init__(self):
        # We replace external library strong rules and simple averages 
        # with an optimized mathematically balanced heuristic.
        pass

    def evaluate(self, f1: float, f2: float, f3: float) -> float:
        # Clamp inputs between 0 and 1 strictly
        f1 = max(0.0, min(1.0, f1))
        f2 = max(0.0, min(1.0, f2))
        f3 = max(0.0, min(1.0, f3))
        
        inputs = [f1, f2, f3]
        
        # Balanced fuzzy heuristic ensuring high signals and low signals are accurately weighted
        fuzzy_score = 0.5 * max(inputs) + 0.3 * (sum(inputs)/3.0) + 0.2 * min(inputs)
        
        return float(fuzzy_score)

fuzzy_engine = FuzzyEngine()
