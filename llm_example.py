"""
Example usage of LLM-Enhanced Data Engineering Agent
Demonstrates AI-powered features using local Ollama (free!)
"""

from llm_agent import LLMDataEngineeringAgent
import os


def main():
    print("=" * 70)
    print("LLM-Enhanced Data Engineering Agent Demo")
    print("=" * 70)
    print()
    
    # Initialize LLM agent (uses local Ollama - no API costs!)
    agent = LLMDataEngineeringAgent(
        output_dir="output",
        model="llama3.2"  # Fast, free, 2GB model
    )
    
    # Check if we have sample data
    if not os.path.exists('sample_data/customers.csv'):
        print("⚠ Sample data not found.")
        print("Run 'python generate_sample_data.py' first.")
        return
    
    print("\n" + "=" * 70)
    print("Loading Sample Data...")
    print("=" * 70)
    
    # Load sample datasets
    agent.load_data('sample_data/customers.csv', 'customers')
    agent.load_data('sample_data/orders.csv', 'orders')
    agent.load_data('sample_data/products.csv', 'products')
    
    print("\n" + "=" * 70)
    print("1. Basic Profiling (Rule-based)")
    print("=" * 70)
    
    # Standard profiling
    agent.profile_dataset('customers')
    profile = agent.profiles['customers']
    print(f"\nCustomers Dataset:")
    print(f"  Rows: {profile['basic_info']['rows']}")
    print(f"  Quality Score: {profile['data_quality']['completeness_score']:.1f}%")
    
    if not agent.llm_available:
        print("\n" + "=" * 70)
        print("⚠ Ollama Not Available")
        print("=" * 70)
        print("\nTo use LLM features:")
        print("1. Install Ollama: https://ollama.ai/download")
        print("2. Run: ollama pull llama3.2")
        print("3. Verify: ollama list")
        print("\nFalling back to rule-based analysis only.")
        return
    
    print("\n" + "=" * 70)
    print("2. AI-Powered: Detect PII Columns")
    print("=" * 70)
    
    pii_columns = agent.detect_pii_columns('customers')
    print(f"\nPII columns detected: {pii_columns}")
    print("These columns should be encrypted/masked for compliance!")
    
    print("\n" + "=" * 70)
    print("3. AI-Powered: Semantic Column Analysis")
    print("=" * 70)
    
    # Analyze specific column with AI
    insights = agent.analyze_column_semantics('customers', 'email')
    print(f"\nAI Analysis of 'email' column:")
    print(insights['llm_insights'])
    
    print("\n" + "=" * 70)
    print("4. AI-Powered: Smart Recommendations")
    print("=" * 70)
    
    recommendations = agent.generate_smart_recommendations('customers')
    print(f"\nAI Recommendations for 'customers' dataset:")
    print(recommendations)
    
    print("\n" + "=" * 70)
    print("5. AI-Powered: Generate Data Dictionary")
    print("=" * 70)
    
    data_dict = agent.generate_data_dictionary('customers')
    print(f"\nBusiness-friendly column descriptions:")
    for col, desc in list(data_dict.items())[:5]:
        print(f"  • {col}: {desc}")
    
    print("\n" + "=" * 70)
    print("6. AI-Powered: Ask Questions About Your Data")
    print("=" * 70)
    
    questions = [
        "What are the main data quality issues?",
        "Which columns should I index?",
        "Is this data suitable for analytics?"
    ]
    
    for question in questions:
        print(f"\nQ: {question}")
        answer = agent.ask_about_data('customers', question)
        print(f"A: {answer}")
    
    print("\n" + "=" * 70)
    print("7. AI-Powered: Discover and Explain Relationships")
    print("=" * 70)
    
    relationships = agent.discover_relationships()
    print(f"\nFound {len(relationships)} relationships")
    
    if relationships:
        # Get AI explanation for first relationship
        first_rel = relationships[0]
        print(f"\nRelationship: {first_rel['from_dataset']}.{first_rel['from_column']} -> "
              f"{first_rel['to_dataset']}.{first_rel['to_column']}")
        
        explanation = agent.explain_relationship(first_rel)
        print(f"\nAI Explanation:")
        print(explanation)
    
    print("\n" + "=" * 70)
    print("8. AI-Powered: Data Quality Issue Analysis")
    print("=" * 70)
    
    quality_analysis = agent.explain_quality_issues('customers')
    print(f"\nDetailed Quality Analysis:")
    print(quality_analysis)
    
    print("\n" + "=" * 70)
    print("Demo Complete!")
    print("=" * 70)
    print("\nYou now have a FREE AI-powered data engineering assistant!")
    print("No API costs, runs locally, fully private.")
    print("\nKey Benefits:")
    print("  ✓ Intelligent recommendations")
    print("  ✓ Semantic understanding")
    print("  ✓ Natural language Q&A")
    print("  ✓ PII detection")
    print("  ✓ Business-friendly explanations")
    print("\nAll powered by local Ollama - 100% free! 🎉")
    print()


if __name__ == "__main__":
    main()
