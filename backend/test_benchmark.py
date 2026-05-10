from app.core.decision_engine import decision_engine
import time

print("--- FuzzyQ Optimization Benchmark ---")

# Simulating a high risk scenario
high_risk_payload = {
    "login_failures": 0.9,
    "unusual_location": 0.85,
    "payload_anomaly": 0.8
}

start_time = time.time()
res = decision_engine.analyze(domain="cyber", features=high_risk_payload)
total_time = (time.time() - start_time) * 1000

print("\n## FuzzyQ Explanation:")
print(f"Decision: {res.recommendation.split(' ')[0]}")
print(f"Confidence: {res.confidence * 100:.0f}%")

print("\ntop Factors:")
for impact in res.xai_explanation.feature_contributions[:2]:
    print(f"* {impact.feature.replace('_', ' ').title()} ({high_risk_payload.get(impact.feature, 0):.1f}) -> {impact.importance}")

print(f"\nReason:\n\"{res.xai_explanation.decision_reason}\"")

print(f"\nConfidence Explain:\n\"{res.xai_explanation.confidence_explanation}\"")

print("\n--- SAMPLE TEST CASE: HIGH RISK INPUTS ---")
print(f"Input: {high_risk_payload}")
print(f"Fuzzy Inference ({res.xai_explanation.module_contributions['fuzzy_logic']*100:.1f}x):  {res.factors.fuzzy * 100:.1f}%")
print(f"Machine Learning ({res.xai_explanation.module_contributions['machine_learning']*100:.1f}x): {res.factors.ml * 100:.1f}%")
print(f"Probabilistic ({res.xai_explanation.module_contributions['probabilistic_simulation']*100:.1f}x):    {res.factors.prob * 100:.1f}%")
print("-" * 40)
print(f"Final Risk:             {res.decision_score * 100:.1f}%")
print(f"Confidence:             {res.confidence * 100:.1f}%")
print(f"Decision:               {res.recommendation}")
print("-" * 40)
print(f"Total Execution Time:   {total_time:.2f} ms")
print(f"[Core GPU Time]:        {res.gpu_acceleration_ms:.2f} ms")
