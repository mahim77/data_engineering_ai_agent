"""
Quick Start Script - Data Engineering AI Agent
Run this script to quickly test the agent with sample data.
"""

from data_engineering_agent import DataEngineeringAgent
import os


def main():
    print("=" * 70)
    print("Data Engineering AI Agent - Quick Start")
    print("=" * 70)
    print()
    
    # Check if sample data exists
    sample_dir = 'sample_data'
    if not os.path.exists(sample_dir):
        print("⚠ Sample data not found.")
        print("Run 'python generate_sample_data.py' first to create sample datasets.")
        print()
        return
    
    # Initialize the agent
    print("Initializing AI Agent...")
    agent = DataEngineeringAgent(output_dir="output")
    print("✓ Agent initialized\n")
    
    # Load sample datasets
    print("Loading sample datasets...")
    datasets = [
        ('sample_data/customers.csv', 'customers'),
        ('sample_data/orders.csv', 'orders'),
        ('sample_data/products.csv', 'products'),
        ('sample_data/order_items.csv', 'order_items'),
        ('sample_data/suppliers.csv', 'suppliers'),
    ]
    
    loaded = []
    for file_path, name in datasets:
        if os.path.exists(file_path):
            try:
                agent.load_data(file_path, name)
                loaded.append(name)
            except Exception as e:
                print(f"⚠ Could not load {file_path}: {e}")
    
    if not loaded:
        print("✗ No datasets could be loaded. Please check the sample_data directory.")
        return
    
    print()
    
    # Profile all datasets
    print("Profiling datasets...")
    for dataset_name in loaded:
        profile = agent.profile_dataset(dataset_name)
        quality = profile['data_quality']
        print(f"  {dataset_name}: {profile['basic_info']['rows']} rows, "
              f"{quality['completeness_score']:.1f}% complete")
    print()
    
    # Generate schemas
    print("Generating schema suggestions...")
    for dataset_name in loaded:
        schema = agent.suggest_schema(dataset_name)
        pk = schema.get('primary_key', 'None detected')
        print(f"  {dataset_name}: Primary Key = {pk}")
    print()
    
    # Discover relationships
    print("Discovering relationships between datasets...")
    relationships = agent.discover_relationships()
    
    if relationships:
        high_conf = [r for r in relationships if r['confidence'] == 'high']
        print(f"  Found {len(relationships)} total relationships")
        print(f"  High confidence: {len(high_conf)}")
        
        print("\n  Top relationships:")
        for rel in sorted(relationships, key=lambda x: x['overlap_percentage'], reverse=True)[:5]:
            print(f"    - {rel['from_dataset']}.{rel['from_column']} → "
                  f"{rel['to_dataset']}.{rel['to_column']}")
            print(f"      Type: {rel['relationship_type']}, "
                  f"Confidence: {rel['confidence']}, "
                  f"Overlap: {rel['overlap_percentage']:.1f}%")
    else:
        print("  No relationships discovered")
    print()
    
    # Generate reports
    print("Generating architecture reports...")
    json_report = agent.generate_architecture_report(output_format='json')
    md_report = agent.generate_architecture_report(output_format='markdown')
    print()
    
    # Export SQL schemas
    print("Exporting SQL schemas...")
    for dataset_name in loaded:
        agent.export_sql_schema(dataset_name, dialect='postgresql')
    print()
    
    # Summary
    print("=" * 70)
    print("Analysis Complete!")
    print("=" * 70)
    print(f"\nAnalyzed {len(loaded)} datasets:")
    for name in loaded:
        print(f"  ✓ {name}")
    
    print(f"\nGenerated outputs in 'output/' directory:")
    print(f"  - Architecture report (JSON)")
    print(f"  - Architecture report (Markdown)")
    print(f"  - SQL schema files for each dataset")
    
    print("\n" + "=" * 70)
    print("Next Steps:")
    print("=" * 70)
    print("1. Review the markdown report in 'output/' directory")
    print("2. Check the SQL schema files for database creation")
    print("3. Examine discovered relationships for data modeling")
    print("4. Use the agent with your own datasets!")
    print()


if __name__ == "__main__":
    main()
