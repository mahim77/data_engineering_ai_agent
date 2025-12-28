"""
Example usage of the Data Engineering AI Agent
This script demonstrates how to use the agent to analyze datasets.
"""

from data_engineering_agent import DataEngineeringAgent


def example_single_dataset():
    """Example: Analyze a single dataset."""
    print("=" * 70)
    print("EXAMPLE 1: Single Dataset Analysis")
    print("=" * 70)
    print()
    
    # Initialize agent
    agent = DataEngineeringAgent(output_dir="output")
    
    # Load your data (replace with your actual file path)
    # agent.load_data('data/customers.csv', 'customers')
    
    # Profile the data
    # profile = agent.profile_dataset('customers')
    # print(f"Dataset has {profile['basic_info']['rows']} rows")
    # print(f"Data quality score: {profile['data_quality']['completeness_score']:.1f}%")
    
    # Suggest schema
    # schema = agent.suggest_schema('customers')
    # print(f"Suggested primary key: {schema.get('primary_key', 'None')}")
    
    # Export SQL schema
    # agent.export_sql_schema('customers', dialect='postgresql')
    
    print("✓ Single dataset analysis complete!")
    print()


def example_multiple_datasets():
    """Example: Analyze multiple datasets and discover relationships."""
    print("=" * 70)
    print("EXAMPLE 2: Multiple Datasets with Relationship Discovery")
    print("=" * 70)
    print()
    
    # Initialize agent
    agent = DataEngineeringAgent(output_dir="output")
    
    # Load multiple datasets (replace with your actual file paths)
    # agent.load_data('data/customers.csv', 'customers')
    # agent.load_data('data/orders.csv', 'orders')
    # agent.load_data('data/products.csv', 'products')
    
    # Profile all datasets
    # for dataset_name in agent.datasets.keys():
    #     agent.profile_dataset(dataset_name)
    #     agent.suggest_schema(dataset_name)
    
    # Discover relationships between datasets
    # relationships = agent.discover_relationships()
    # print(f"Found {len(relationships)} relationships:")
    # for rel in relationships:
    #     print(f"  - {rel['from_dataset']}.{rel['from_column']} -> "
    #           f"{rel['to_dataset']}.{rel['to_column']} "
    #           f"({rel['relationship_type']}, confidence: {rel['confidence']})")
    
    # Generate comprehensive report
    # report_path = agent.generate_architecture_report(output_format='markdown')
    # print(f"Report saved to: {report_path}")
    
    print("✓ Multiple dataset analysis complete!")
    print()


def example_data_quality_assessment():
    """Example: Focus on data quality assessment."""
    print("=" * 70)
    print("EXAMPLE 3: Data Quality Assessment")
    print("=" * 70)
    print()
    
    # Initialize agent
    agent = DataEngineeringAgent(output_dir="output")
    
    # Load your data
    # agent.load_data('data/sales_data.csv', 'sales')
    
    # Profile for quality issues
    # profile = agent.profile_dataset('sales')
    # quality = profile['data_quality']
    
    # print("Data Quality Report:")
    # print(f"  Completeness: {quality['completeness_score']:.1f}%")
    # print(f"  Duplicate Rate: {quality['duplicate_rate']:.1f}%")
    # print(f"  Total Null Cells: {quality['total_null_cells']}")
    
    # if quality['quality_issues']:
    #     print("\nQuality Issues Detected:")
    #     for issue in quality['quality_issues']:
    #         print(f"  ⚠ {issue}")
    
    # print("\nColumn-level Analysis:")
    # for col_name, col_info in profile['columns'].items():
    #     if col_info['null_percentage'] > 0:
    #         print(f"  - {col_name}: {col_info['null_percentage']:.1f}% missing")
    
    print("✓ Data quality assessment complete!")
    print()


def example_custom_workflow():
    """Example: Custom workflow for specific business needs."""
    print("=" * 70)
    print("EXAMPLE 4: Custom Workflow")
    print("=" * 70)
    print()
    
    # Initialize agent
    agent = DataEngineeringAgent(output_dir="output")
    
    # Step 1: Load all your datasets
    datasets_to_load = [
        # ('data/dim_customer.csv', 'dim_customer'),
        # ('data/dim_product.csv', 'dim_product'),
        # ('data/fact_sales.csv', 'fact_sales'),
    ]
    
    # for file_path, name in datasets_to_load:
    #     agent.load_data(file_path, name)
    
    # Step 2: Profile and analyze each dataset
    # for dataset_name in agent.datasets.keys():
    #     print(f"\nAnalyzing {dataset_name}...")
    #     profile = agent.profile_dataset(dataset_name)
    #     schema = agent.suggest_schema(dataset_name)
    #     
    #     # Export individual SQL schemas
    #     agent.export_sql_schema(dataset_name, dialect='postgresql')
    
    # Step 3: Discover relationships (for star schema design)
    # print("\nDiscovering relationships...")
    # relationships = agent.discover_relationships()
    
    # Step 4: Generate comprehensive documentation
    # print("\nGenerating architecture documentation...")
    # agent.generate_architecture_report(output_format='markdown')
    # agent.generate_architecture_report(output_format='json')
    
    print("✓ Custom workflow complete!")
    print()


if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("Data Engineering AI Agent - Examples")
    print("=" * 70)
    print()
    print("This script contains examples of how to use the agent.")
    print("Uncomment the code in each function to try different features.")
    print()
    
    # Run examples (uncomment to execute)
    example_single_dataset()
    example_multiple_datasets()
    example_data_quality_assessment()
    example_custom_workflow()
    
    print("=" * 70)
    print("For more details, see the main agent file or documentation.")
    print("=" * 70)
