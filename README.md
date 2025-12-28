# Data Engineering AI Agent

An intelligent AI agent designed to automate data engineering tasks including data profiling, architecture design, schema modeling, and relationship discovery for structured datasets.

## Features

### 🔍 Data Profiling
- Comprehensive statistical analysis of datasets
- Data quality assessment and issue detection
- Column-level profiling with semantic type inference
- Missing value analysis and distribution statistics
- Identification of data quality issues

### 🏗️ Data Architecture & Modeling
- Automatic schema inference from data
- SQL data type suggestions
- Primary key detection and recommendations
- Index recommendations for optimal query performance
- Database constraint suggestions (NOT NULL, UNIQUE, CHECK)

### 🔗 Relationship Discovery
- Automatic detection of relationships between datasets
- Relationship type identification (one-to-one, one-to-many, many-to-many)
- Confidence scoring for discovered relationships
- Foreign key candidate identification

### 📊 Documentation & Reporting
- Comprehensive architecture reports in JSON and Markdown formats
- SQL DDL generation for multiple database dialects
- Data architecture recommendations
- Visual relationship mapping

## Installation

1. Clone or download this repository
2. Install required dependencies:

```powershell
pip install -r requirements.txt
```

## Quick Start

### Basic Usage

```python
from data_engineering_agent import DataEngineeringAgent

# Initialize the agent
agent = DataEngineeringAgent(output_dir="output")

# Load your data
agent.load_data('data/customers.csv', 'customers')

# Profile the dataset
profile = agent.profile_dataset('customers')

# Get schema suggestions
schema = agent.suggest_schema('customers')

# Export SQL schema
agent.export_sql_schema('customers', dialect='postgresql')
```

### Analyzing Multiple Datasets

```python
# Load multiple datasets
agent.load_data('data/customers.csv', 'customers')
agent.load_data('data/orders.csv', 'orders')
agent.load_data('data/products.csv', 'products')

# Profile all datasets
for dataset_name in agent.datasets.keys():
    agent.profile_dataset(dataset_name)
    agent.suggest_schema(dataset_name)

# Discover relationships
relationships = agent.discover_relationships()

# Generate comprehensive report
agent.generate_architecture_report(output_format='markdown')
```

## Supported Data Formats

- CSV (`.csv`)
- Excel (`.xlsx`, `.xls`)
- JSON (`.json`)
- Parquet (`.parquet`)

## Key Methods

### `load_data(file_path, dataset_name=None)`
Load structured data from various file formats.

**Parameters:**
- `file_path` (str): Path to the data file
- `dataset_name` (str, optional): Name for the dataset (defaults to filename)

**Returns:** Name of the loaded dataset

### `profile_dataset(dataset_name)`
Perform comprehensive data profiling on a dataset.

**Parameters:**
- `dataset_name` (str): Name of the dataset to profile

**Returns:** Dictionary containing profiling results including:
- Basic information (rows, columns, memory usage)
- Column-level statistics
- Data quality metrics
- Semantic type inference

### `suggest_schema(dataset_name)`
Generate database schema suggestions including data types, constraints, and keys.

**Parameters:**
- `dataset_name` (str): Name of the dataset

**Returns:** Dictionary containing:
- Column definitions with SQL types
- Primary key suggestions
- Index recommendations
- Constraint suggestions

### `discover_relationships()`
Discover potential relationships between loaded datasets.

**Returns:** List of discovered relationships with:
- Source and target datasets/columns
- Relationship type
- Confidence level
- Data overlap percentage

### `generate_architecture_report(output_format='json')`
Generate a comprehensive data architecture report.

**Parameters:**
- `output_format` (str): Format for the report ('json' or 'markdown')

**Returns:** Path to the generated report

### `export_sql_schema(dataset_name, dialect='postgresql')`
Export suggested schema as SQL DDL statements.

**Parameters:**
- `dataset_name` (str): Name of the dataset
- `dialect` (str): SQL dialect ('postgresql', 'mysql', 'sqlite')

**Returns:** SQL DDL statements as string

## Use Cases

### 1. Data Lake/Warehouse Design
- Analyze raw data files before ingestion
- Design optimal table structures
- Identify normalization opportunities
- Plan data warehouse schemas (star/snowflake)

### 2. Data Migration Projects
- Profile source systems data
- Map relationships between legacy tables
- Generate target schema DDL
- Identify data quality issues before migration

### 3. Data Quality Assessment
- Detect missing values and nulls
- Identify duplicate records
- Find data type inconsistencies
- Generate quality scorecards

### 4. Database Modernization
- Analyze existing flat files or exports
- Design normalized relational schemas
- Optimize indexes and constraints
- Document data architecture

### 5. Data Documentation
- Auto-generate data dictionaries
- Create ER diagrams from data
- Document table relationships
- Produce architecture documentation

## Output Files

The agent generates several output files in the specified output directory:

- `architecture_report_YYYYMMDD_HHMMSS.json` - Complete analysis in JSON format
- `architecture_report_YYYYMMDD_HHMMSS.md` - Readable Markdown report
- `{dataset_name}_schema.sql` - SQL DDL for each dataset

## Example Workflow

```python
from data_engineering_agent import DataEngineeringAgent

# Initialize
agent = DataEngineeringAgent(output_dir="output")

# Load datasets
agent.load_data('sales_data.csv', 'sales')
agent.load_data('customer_data.csv', 'customers')
agent.load_data('product_catalog.csv', 'products')

# Analyze each dataset
for dataset in ['sales', 'customers', 'products']:
    print(f"\nAnalyzing {dataset}...")
    
    # Profile
    profile = agent.profile_dataset(dataset)
    print(f"  Rows: {profile['basic_info']['rows']}")
    print(f"  Quality: {profile['data_quality']['completeness_score']:.1f}%")
    
    # Schema
    schema = agent.suggest_schema(dataset)
    print(f"  Primary Key: {schema.get('primary_key', 'None detected')}")
    
    # Export SQL
    agent.export_sql_schema(dataset, dialect='postgresql')

# Discover relationships
print("\nDiscovering relationships...")
relationships = agent.discover_relationships()
for rel in relationships:
    if rel['confidence'] == 'high':
        print(f"  {rel['from_dataset']}.{rel['from_column']} -> "
              f"{rel['to_dataset']}.{rel['to_column']} "
              f"({rel['relationship_type']})")

# Generate reports
print("\nGenerating documentation...")
agent.generate_architecture_report(output_format='markdown')
agent.generate_architecture_report(output_format='json')

print("\n✓ Analysis complete! Check the 'output' directory.")
```

## Data Profiling Details

The agent provides detailed profiling for each column:

**Numeric Columns:**
- Min, max, mean, median, standard deviation
- Count of zeros and negative values
- Distribution analysis

**Datetime Columns:**
- Date range (min/max)
- Time span analysis
- Temporal pattern detection

**Categorical/Text Columns:**
- Unique value counts
- Most common values and frequencies
- Average text length
- Cardinality analysis

**Semantic Type Detection:**
- Identifiers (IDs, keys)
- Email addresses
- Phone numbers
- Dates and timestamps
- Currency/monetary values
- Percentages
- General text vs. categorical data

## Architecture Recommendations

The agent automatically generates recommendations including:

- Missing primary key warnings
- Data quality improvement suggestions
- Normalization opportunities
- Foreign key constraint recommendations
- Index optimization suggestions
- Data validation rule proposals

## Advanced Features

### Custom Analysis
Extend the agent by accessing internal methods:

```python
# Get specific column profile
profile = agent.profiles['customers']
email_column = profile['columns']['email']
print(f"Email uniqueness: {email_column['unique_percentage']}%")

# Check relationship confidence
high_conf_rels = [r for r in agent.relationships if r['confidence'] == 'high']
```

### Export Options
```python
# Export to different SQL dialects
agent.export_sql_schema('customers', dialect='postgresql')
agent.export_sql_schema('customers', dialect='mysql')
agent.export_sql_schema('customers', dialect='sqlite')
```

## Requirements

- Python 3.8+
- pandas 2.0.0+
- numpy 1.24.0+
- openpyxl 3.1.0+ (for Excel support)
- pyarrow 12.0.0+ (for Parquet support)

## Limitations

- Designed for structured tabular data
- Relationship discovery based on value overlap (not semantic understanding)
- Best suited for datasets that fit in memory
- SQL generation supports common dialects but may need manual adjustment

## Future Enhancements

Potential future features:
- ER diagram visualization
- Support for semi-structured data (nested JSON, XML)
- Integration with data catalogs
- Machine learning-based pattern detection
- Automated data lineage tracking
- Support for streaming data sources

## License

This project is provided as-is for data engineering automation purposes.

## Contributing

Feel free to extend and customize the agent for your specific needs. The modular design makes it easy to add new profiling metrics, relationship detection algorithms, or export formats.

## Support

For issues or questions:
1. Check the example usage in `example_usage.py`
2. Review the comprehensive docstrings in `data_engineering_agent.py`
3. Examine the generated reports for insights

---

**Happy Data Engineering! 🚀**
