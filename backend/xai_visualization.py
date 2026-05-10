import matplotlib.pyplot as plt
import numpy as np

def generate_xai_dashboard(xai_explanation, final_score, confidence, filename="xai_dashboard.png"):
    """
    Generates a visual dashboard explaining the FuzzyQ decision.
    """
    # Styling configurations
    plt.style.use('dark_background')
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # 1. Feature Contributions Bar Chart
    features = [f.feature.replace('_', ' ').title() for f in xai_explanation.feature_contributions]
    impacts = [f.impact for f in xai_explanation.feature_contributions]

    bars = ax1.barh(features, impacts, color='#00ff99')
    ax1.set_xlabel('Contribution to Risk Score')
    ax1.set_title('Feature Contribution Breakdown')
    ax1.invert_yaxis()  # Highest impact at the top

    for bar in bars:
        width = bar.get_width()
        ax1.text(width, bar.get_y() + bar.get_height()/2, f'{width:.2f}', 
                 ha='left', va='center', fontweight='bold', color='white')

    # 2. Module Distribution Donut Chart
    labels = list(xai_explanation.module_contributions.keys())
    sizes = list(xai_explanation.module_contributions.values())
    colors = ['#ffcc00', '#ff3366', '#33ccff']

    wedges, texts, autotexts = ax2.pie(
        sizes, labels=[l.replace('_', ' ').title() for l in labels], autopct='%1.1f%%',
        startangle=140, colors=colors, wedgeprops=dict(width=0.3, edgecolor='black')
    )
    plt.setp(autotexts, size=10, weight="bold", color="black")
    ax2.set_title('Module Impact on Final Decision')
    
    # Infographic text in middle of donut
    ax2.text(0, 0, f"Risk\n{final_score*100:.1f}%\nConf\n{confidence*100:.0f}%", 
             ha='center', va='center', fontsize=12, fontweight='bold', color='white')

    plt.suptitle('FuzzyQ AI Explainability (XAI) Report', fontsize=16, fontweight='bold', y=1.02)
    plt.tight_layout()
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"XAI Visual Dashboard exported to {filename}")

if __name__ == "__main__":
    from app.core.decision_engine import decision_engine
    res = decision_engine.analyze("cyber", {"login_failures": 0.9, "unusual_location": 0.85, "payload_anomaly": 0.8})
    generate_xai_dashboard(res.xai_explanation, res.decision_score, res.confidence)
