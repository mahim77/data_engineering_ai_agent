"""
Data Engineering AI Agent
A comprehensive tool for data profiling, architecture design, modeling, and relationship discovery.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Any, Optional, Tuple
import json
from datetime import datetime
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')


class DataEngineeringAgent:
    """
    AI Agent for automated data engineering tasks including:
    - Data profiling and quality assessment
    - Schema inference and data modeling
    - Relationship discovery between datasets
    - Data architecture recommendations
    """
    
    def __init__(self, output_dir: str = "output"):
        """Initialize the Data Engineering Agent."""
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        self.datasets: Dict[str, pd.DataFrame] = {}
        self.profiles: Dict[str, Dict] = {}
        self.relationships: List[Dict] = []
        self.schema_suggestions: Dict[str, Dict] = {}
        
    def load_data(self, file_path: str, dataset_name: Optional[str] = None) -> str:
        """
        Load structured data from various formats (CSV, Excel, JSON, Parquet).
        
        Args:
            file_path: Path to the data file
            dataset_name: Optional name for the dataset (defaults to filename)
            
        Returns:
            Name of the loaded dataset
        """
        file_path = Path(file_path)
        if dataset_name is None:
            dataset_name = file_path.stem
            
        # Load based on file extension
        ext = file_path.suffix.lower()
        
        try:
            if ext == '.csv':
                df = pd.read_csv(file_path)
            elif ext in ['.xlsx', '.xls']:
                df = pd.read_excel(file_path)
            elif ext == '.json':
                df = pd.read_json(file_path)
            elif ext == '.parquet':
                df = pd.read_parquet(file_path)
            else:
                raise ValueError(f"Unsupported file format: {ext}")
                
            self.datasets[dataset_name] = df
            print(f"✓ Loaded dataset '{dataset_name}': {df.shape[0]} rows × {df.shape[1]} columns")
            return dataset_name
            
        except Exception as e:
            print(f"✗ Error loading {file_path}: {str(e)}")
            raise
    
    def profile_dataset(self, dataset_name: str) -> Dict[str, Any]:
        """
        Perform comprehensive data profiling on a dataset.
        
        Args:
            dataset_name: Name of the dataset to profile
            
        Returns:
            Dictionary containing profiling results
        """
        if dataset_name not in self.datasets:
            raise ValueError(f"Dataset '{dataset_name}' not found")
            
        df = self.datasets[dataset_name]
        profile = {
            'dataset_name': dataset_name,
            'timestamp': datetime.now().isoformat(),
            'basic_info': self._get_basic_info(df),
            'columns': {},
            'data_quality': self._assess_data_quality(df),
            'statistics': self._get_statistics(df)
        }
        
        # Profile each column
        for col in df.columns:
            profile['columns'][col] = self._profile_column(df[col], col)
        
        self.profiles[dataset_name] = profile
        print(f"✓ Profiled dataset '{dataset_name}'")
        return profile
    
    def _get_basic_info(self, df: pd.DataFrame) -> Dict:
        """Get basic information about the dataset."""
        return {
            'rows': len(df),
            'columns': len(df.columns),
            'memory_usage_mb': df.memory_usage(deep=True).sum() / 1024**2,
            'duplicate_rows': df.duplicated().sum(),
            'column_names': list(df.columns)
        }
    
    def _profile_column(self, series: pd.Series, col_name: str) -> Dict:
        """Profile a single column."""
        profile = {
            'name': col_name,
            'dtype': str(series.dtype),
            'inferred_type': self._infer_semantic_type(series),
            'null_count': series.isna().sum(),
            'null_percentage': (series.isna().sum() / len(series)) * 100,
            'unique_count': series.nunique(),
            'unique_percentage': (series.nunique() / len(series)) * 100,
        }
        
        # Add statistics based on data type
        if pd.api.types.is_numeric_dtype(series):
            profile.update(self._numeric_stats(series))
        elif pd.api.types.is_datetime64_any_dtype(series):
            profile.update(self._datetime_stats(series))
        else:
            profile.update(self._categorical_stats(series))
            
        return profile
    
    def _infer_semantic_type(self, series: pd.Series) -> str:
        """Infer the semantic type of a column."""
        col_name = series.name.lower()
        
        # Check by name patterns
        if any(x in col_name for x in ['id', '_id', 'key']):
            return 'identifier'
        elif any(x in col_name for x in ['email', 'mail']):
            return 'email'
        elif any(x in col_name for x in ['phone', 'tel', 'mobile']):
            return 'phone'
        elif any(x in col_name for x in ['date', 'time', 'timestamp']):
            return 'datetime'
        elif any(x in col_name for x in ['name', 'title']):
            return 'text'
        elif any(x in col_name for x in ['amount', 'price', 'cost', 'salary']):
            return 'currency'
        elif any(x in col_name for x in ['percent', 'rate', 'ratio']):
            return 'percentage'
        
        # Check by data characteristics
        if pd.api.types.is_numeric_dtype(series):
            if series.nunique() < 10 and len(series) > 50:
                return 'categorical_numeric'
            return 'numeric'
        elif pd.api.types.is_datetime64_any_dtype(series):
            return 'datetime'
        elif series.nunique() < 50:
            return 'categorical'
        else:
            return 'text'
    
    def _numeric_stats(self, series: pd.Series) -> Dict:
        """Calculate statistics for numeric columns."""
        return {
            'min': float(series.min()) if not series.isna().all() else None,
            'max': float(series.max()) if not series.isna().all() else None,
            'mean': float(series.mean()) if not series.isna().all() else None,
            'median': float(series.median()) if not series.isna().all() else None,
            'std': float(series.std()) if not series.isna().all() else None,
            'zeros': int((series == 0).sum()),
            'negatives': int((series < 0).sum())
        }
    
    def _datetime_stats(self, series: pd.Series) -> Dict:
        """Calculate statistics for datetime columns."""
        valid = series.dropna()
        return {
            'min': str(valid.min()) if len(valid) > 0 else None,
            'max': str(valid.max()) if len(valid) > 0 else None,
            'range_days': (valid.max() - valid.min()).days if len(valid) > 0 else None
        }
    
    def _categorical_stats(self, series: pd.Series) -> Dict:
        """Calculate statistics for categorical/text columns."""
        value_counts = series.value_counts()
        return {
            'most_common': str(value_counts.index[0]) if len(value_counts) > 0 else None,
            'most_common_freq': int(value_counts.iloc[0]) if len(value_counts) > 0 else None,
            'avg_length': float(series.astype(str).str.len().mean()) if not series.isna().all() else None
        }
    
    def _assess_data_quality(self, df: pd.DataFrame) -> Dict:
        """Assess overall data quality."""
        total_cells = df.shape[0] * df.shape[1]
        null_cells = df.isna().sum().sum()
        
        return {
            'completeness_score': ((total_cells - null_cells) / total_cells) * 100,
            'duplicate_rate': (df.duplicated().sum() / len(df)) * 100,
            'columns_with_nulls': df.columns[df.isna().any()].tolist(),
            'total_null_cells': int(null_cells),
            'quality_issues': self._identify_quality_issues(df)
        }
    
    def _identify_quality_issues(self, df: pd.DataFrame) -> List[str]:
        """Identify potential data quality issues."""
        issues = []
        
        for col in df.columns:
            null_pct = (df[col].isna().sum() / len(df)) * 100
            if null_pct > 50:
                issues.append(f"Column '{col}' has {null_pct:.1f}% missing values")
            
            if df[col].dtype == 'object':
                # Check for mixed types
                sample = df[col].dropna().head(100)
                if len(sample) > 0:
                    types = sample.apply(type).nunique()
                    if types > 1:
                        issues.append(f"Column '{col}' may have mixed data types")
        
        return issues
    
    def _get_statistics(self, df: pd.DataFrame) -> Dict:
        """Get overall dataset statistics."""
        return {
            'numeric_columns': len(df.select_dtypes(include=[np.number]).columns),
            'categorical_columns': len(df.select_dtypes(include=['object']).columns),
            'datetime_columns': len(df.select_dtypes(include=['datetime64']).columns),
            'high_cardinality_columns': [
                col for col in df.columns 
                if df[col].nunique() / len(df) > 0.95
            ],
            'low_cardinality_columns': [
                col for col in df.columns 
                if df[col].nunique() < 10
            ]
        }
    
    def suggest_schema(self, dataset_name: str) -> Dict[str, Any]:
        """
        Suggest a database schema for the dataset including data types,
        constraints, and potential primary/foreign keys.
        
        Args:
            dataset_name: Name of the dataset
            
        Returns:
            Dictionary containing schema suggestions
        """
        if dataset_name not in self.datasets:
            raise ValueError(f"Dataset '{dataset_name}' not found")
        
        if dataset_name not in self.profiles:
            self.profile_dataset(dataset_name)
        
        df = self.datasets[dataset_name]
        profile = self.profiles[dataset_name]
        
        schema = {
            'table_name': dataset_name,
            'columns': [],
            'primary_key': self._suggest_primary_key(df, profile),
            'indexes': self._suggest_indexes(df, profile),
            'constraints': self._suggest_constraints(df, profile)
        }
        
        # Define column schemas
        for col in df.columns:
            col_profile = profile['columns'][col]
            schema['columns'].append({
                'name': col,
                'sql_type': self._suggest_sql_type(col_profile),
                'nullable': col_profile['null_count'] > 0,
                'unique': col_profile['unique_percentage'] > 95,
                'inferred_type': col_profile['inferred_type']
            })
        
        self.schema_suggestions[dataset_name] = schema
        print(f"✓ Generated schema suggestion for '{dataset_name}'")
        return schema
    
    def _suggest_sql_type(self, col_profile: Dict) -> str:
        """Suggest SQL data type based on column profile."""
        dtype = col_profile['dtype']
        inferred = col_profile['inferred_type']
        
        if 'int' in dtype.lower():
            return 'INTEGER'
        elif 'float' in dtype.lower():
            return 'DECIMAL(18,4)'
        elif inferred == 'datetime':
            return 'TIMESTAMP'
        elif inferred == 'identifier':
            avg_len = col_profile.get('avg_length', 50)
            return f'VARCHAR({int(avg_len * 2)})'
        elif inferred in ['categorical', 'categorical_numeric']:
            return 'VARCHAR(100)'
        elif inferred == 'email':
            return 'VARCHAR(255)'
        elif inferred == 'phone':
            return 'VARCHAR(20)'
        elif inferred == 'text':
            avg_len = col_profile.get('avg_length', 100)
            if avg_len > 500:
                return 'TEXT'
            return f'VARCHAR({int(avg_len * 2)})'
        else:
            return 'VARCHAR(255)'
    
    def _suggest_primary_key(self, df: pd.DataFrame, profile: Dict) -> Optional[str]:
        """Suggest a primary key for the table."""
        for col in df.columns:
            col_profile = profile['columns'][col]
            # A good PK is unique, non-null, and often an identifier
            if (col_profile['unique_percentage'] > 99.9 and 
                col_profile['null_count'] == 0):
                if col_profile['inferred_type'] == 'identifier':
                    return col
        
        # Check for common PK names
        for col in df.columns:
            col_lower = col.lower()
            if col_lower in ['id', 'pk', f"{profile['dataset_name']}_id"]:
                col_profile = profile['columns'][col]
                if col_profile['null_count'] == 0:
                    return col
        
        return None
    
    def _suggest_indexes(self, df: pd.DataFrame, profile: Dict) -> List[str]:
        """Suggest indexes for the table."""
        indexes = []
        
        for col in df.columns:
            col_profile = profile['columns'][col]
            inferred = col_profile['inferred_type']
            
            # Index foreign keys and frequently queried columns
            if inferred == 'identifier' and col != self._suggest_primary_key(df, profile):
                indexes.append(col)
            elif inferred == 'datetime':
                indexes.append(col)
            elif col_profile['unique_percentage'] > 80:
                indexes.append(col)
        
        return indexes[:5]  # Limit to 5 indexes
    
    def _suggest_constraints(self, df: pd.DataFrame, profile: Dict) -> List[Dict]:
        """Suggest constraints for the table."""
        constraints = []
        
        for col in df.columns:
            col_profile = profile['columns'][col]
            
            # NOT NULL constraint
            if col_profile['null_count'] == 0:
                constraints.append({
                    'type': 'NOT NULL',
                    'column': col
                })
            
            # UNIQUE constraint
            if col_profile['unique_percentage'] > 99 and col != self._suggest_primary_key(df, profile):
                constraints.append({
                    'type': 'UNIQUE',
                    'column': col
                })
            
            # CHECK constraints for numeric columns
            if 'min' in col_profile and col_profile.get('negatives', 0) == 0:
                constraints.append({
                    'type': 'CHECK',
                    'column': col,
                    'condition': f'{col} >= 0'
                })
        
        return constraints
    
    def discover_relationships(self) -> List[Dict[str, Any]]:
        """
        Discover potential relationships between loaded datasets.
        
        Returns:
            List of discovered relationships
        """
        if len(self.datasets) < 2:
            print("⚠ Need at least 2 datasets to discover relationships")
            return []
        
        # Ensure all datasets are profiled
        for dataset_name in self.datasets:
            if dataset_name not in self.profiles:
                self.profile_dataset(dataset_name)
        
        self.relationships = []
        dataset_names = list(self.datasets.keys())
        
        # Compare each pair of datasets
        for i, ds1_name in enumerate(dataset_names):
            for ds2_name in dataset_names[i+1:]:
                rels = self._find_relationships_between(ds1_name, ds2_name)
                self.relationships.extend(rels)
        
        print(f"✓ Discovered {len(self.relationships)} potential relationships")
        return self.relationships
    
    def _find_relationships_between(self, ds1_name: str, ds2_name: str) -> List[Dict]:
        """Find relationships between two specific datasets."""
        df1 = self.datasets[ds1_name]
        df2 = self.datasets[ds2_name]
        profile1 = self.profiles[ds1_name]
        profile2 = self.profiles[ds2_name]
        
        relationships = []
        
        for col1 in df1.columns:
            for col2 in df2.columns:
                # Check for potential foreign key relationships
                relationship = self._check_column_relationship(
                    df1, col1, profile1['columns'][col1],
                    df2, col2, profile2['columns'][col2],
                    ds1_name, ds2_name
                )
                
                if relationship:
                    relationships.append(relationship)
        
        return relationships
    
    def _check_column_relationship(self, df1, col1, prof1, df2, col2, prof2, ds1_name, ds2_name) -> Optional[Dict]:
        """Check if two columns have a relationship."""
        # Skip if data types are incompatible
        if prof1['dtype'] != prof2['dtype']:
            return None
        
        # Skip if both are text with high cardinality (unlikely to be keys)
        if prof1['inferred_type'] == 'text' and prof1['unique_percentage'] > 95:
            if prof2['inferred_type'] == 'text' and prof2['unique_percentage'] > 95:
                return None
        
        # Check for name similarity
        name_similar = col1.lower() == col2.lower() or \
                      col1.lower().endswith(col2.lower()) or \
                      col2.lower().endswith(col1.lower())
        
        # Check for value overlap
        set1 = set(df1[col1].dropna().unique())
        set2 = set(df2[col2].dropna().unique())
        
        if len(set1) == 0 or len(set2) == 0:
            return None
        
        overlap = len(set1.intersection(set2))
        overlap_pct = (overlap / min(len(set1), len(set2))) * 100
        
        # Determine relationship type
        if overlap_pct > 50:  # Significant overlap
            relationship_type = self._determine_relationship_type(
                prof1, prof2, overlap_pct
            )
            
            confidence = 'high' if overlap_pct > 80 and name_similar else 'medium'
            confidence = 'low' if overlap_pct < 70 and not name_similar else confidence
            
            return {
                'from_dataset': ds1_name,
                'from_column': col1,
                'to_dataset': ds2_name,
                'to_column': col2,
                'relationship_type': relationship_type,
                'overlap_percentage': round(overlap_pct, 2),
                'confidence': confidence,
                'name_similarity': name_similar
            }
        
        return None
    
    def _determine_relationship_type(self, prof1: Dict, prof2: Dict, overlap_pct: float) -> str:
        """Determine the type of relationship between columns."""
        unique1 = prof1['unique_percentage']
        unique2 = prof2['unique_percentage']
        
        # Both unique -> one-to-one
        if unique1 > 95 and unique2 > 95:
            return 'one-to-one'
        
        # One unique, one not -> one-to-many
        elif unique1 > 95 and unique2 < 95:
            return 'one-to-many'
        elif unique2 > 95 and unique1 < 95:
            return 'many-to-one'
        
        # Neither unique -> many-to-many
        else:
            return 'many-to-many'
    
    def generate_architecture_report(self, output_format: str = 'json') -> str:
        """
        Generate a comprehensive data architecture report.
        
        Args:
            output_format: Format for the report ('json', 'markdown', 'html')
            
        Returns:
            Path to the generated report
        """
        report = {
            'generated_at': datetime.now().isoformat(),
            'datasets': {},
            'relationships': self.relationships,
            'recommendations': self._generate_recommendations()
        }
        
        # Include dataset information
        for dataset_name in self.datasets:
            if dataset_name not in self.profiles:
                self.profile_dataset(dataset_name)
            if dataset_name not in self.schema_suggestions:
                self.suggest_schema(dataset_name)
            
            report['datasets'][dataset_name] = {
                'profile': self.profiles[dataset_name],
                'schema': self.schema_suggestions[dataset_name]
            }
        
        # Save report
        if output_format == 'json':
            output_path = self.output_dir / f'architecture_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
            with open(output_path, 'w') as f:
                json.dump(report, f, indent=2, default=str)
        
        elif output_format == 'markdown':
            output_path = self.output_dir / f'architecture_report_{datetime.now().strftime("%Y%m%d_%H%M%S")}.md'
            md_content = self._generate_markdown_report(report)
            with open(output_path, 'w') as f:
                f.write(md_content)
        
        else:
            raise ValueError(f"Unsupported output format: {output_format}")
        
        print(f"✓ Generated architecture report: {output_path}")
        return str(output_path)
    
    def _generate_recommendations(self) -> List[str]:
        """Generate architecture and design recommendations."""
        recommendations = []
        
        # Check for missing primary keys
        for dataset_name, schema in self.schema_suggestions.items():
            if not schema.get('primary_key'):
                recommendations.append(
                    f"Consider adding a primary key to '{dataset_name}' table"
                )
        
        # Check for data quality issues
        for dataset_name, profile in self.profiles.items():
            quality = profile['data_quality']
            if quality['completeness_score'] < 90:
                recommendations.append(
                    f"Dataset '{dataset_name}' has low completeness ({quality['completeness_score']:.1f}%). "
                    "Consider implementing data validation and cleaning procedures."
                )
        
        # Check for relationship integrity
        high_confidence_rels = [r for r in self.relationships if r['confidence'] == 'high']
        if high_confidence_rels:
            recommendations.append(
                f"Found {len(high_confidence_rels)} high-confidence relationships. "
                "Consider implementing foreign key constraints."
            )
        
        # Check for normalization opportunities
        for dataset_name in self.datasets:
            df = self.datasets[dataset_name]
            if len(df.columns) > 20:
                recommendations.append(
                    f"Dataset '{dataset_name}' has {len(df.columns)} columns. "
                    "Consider normalizing into multiple related tables."
                )
        
        return recommendations
    
    def _generate_markdown_report(self, report: Dict) -> str:
        """Generate a markdown formatted report."""
        md = f"# Data Architecture Report\n\n"
        md += f"**Generated:** {report['generated_at']}\n\n"
        md += "---\n\n"
        
        # Executive Summary
        md += "## Executive Summary\n\n"
        md += f"- **Total Datasets:** {len(report['datasets'])}\n"
        md += f"- **Relationships Discovered:** {len(report['relationships'])}\n"
        md += f"- **Recommendations:** {len(report['recommendations'])}\n\n"
        
        # Datasets
        md += "## Datasets Overview\n\n"
        for dataset_name, data in report['datasets'].items():
            profile = data['profile']
            schema = data['schema']
            basic = profile['basic_info']
            quality = profile['data_quality']
            
            md += f"### {dataset_name}\n\n"
            md += f"**Dimensions:** {basic['rows']} rows × {basic['columns']} columns\n\n"
            md += f"**Data Quality:** {quality['completeness_score']:.1f}% complete\n\n"
            
            if schema.get('primary_key'):
                md += f"**Primary Key:** `{schema['primary_key']}`\n\n"
            
            md += "**Columns:**\n\n"
            md += "| Column | Type | SQL Type | Nullable | Unique % |\n"
            md += "|--------|------|----------|----------|----------|\n"
            
            for col in schema['columns']:
                col_prof = profile['columns'][col['name']]
                md += f"| {col['name']} | {col['inferred_type']} | {col['sql_type']} | "
                md += f"{'Yes' if col['nullable'] else 'No'} | {col_prof['unique_percentage']:.1f}% |\n"
            
            md += "\n"
        
        # Relationships
        if report['relationships']:
            md += "## Discovered Relationships\n\n"
            md += "| From | To | Type | Confidence | Overlap % |\n"
            md += "|------|-----|------|------------|----------|\n"
            
            for rel in report['relationships']:
                md += f"| {rel['from_dataset']}.{rel['from_column']} | "
                md += f"{rel['to_dataset']}.{rel['to_column']} | "
                md += f"{rel['relationship_type']} | {rel['confidence']} | "
                md += f"{rel['overlap_percentage']:.1f}% |\n"
            
            md += "\n"
        
        # Recommendations
        if report['recommendations']:
            md += "## Recommendations\n\n"
            for i, rec in enumerate(report['recommendations'], 1):
                md += f"{i}. {rec}\n"
            md += "\n"
        
        return md
    
    def export_sql_schema(self, dataset_name: str, dialect: str = 'postgresql') -> str:
        """
        Export the suggested schema as SQL DDL statements.
        
        Args:
            dataset_name: Name of the dataset
            dialect: SQL dialect ('postgresql', 'mysql', 'sqlite')
            
        Returns:
            SQL DDL statements
        """
        if dataset_name not in self.schema_suggestions:
            self.suggest_schema(dataset_name)
        
        schema = self.schema_suggestions[dataset_name]
        sql = f"-- Table: {schema['table_name']}\n"
        sql += f"CREATE TABLE {schema['table_name']} (\n"
        
        # Columns
        col_defs = []
        for col in schema['columns']:
            col_def = f"    {col['name']} {col['sql_type']}"
            if not col['nullable']:
                col_def += " NOT NULL"
            if col['unique']:
                col_def += " UNIQUE"
            col_defs.append(col_def)
        
        # Primary key
        if schema.get('primary_key'):
            col_defs.append(f"    PRIMARY KEY ({schema['primary_key']})")
        
        sql += ",\n".join(col_defs)
        sql += "\n);\n\n"
        
        # Indexes
        for idx_col in schema.get('indexes', []):
            sql += f"CREATE INDEX idx_{schema['table_name']}_{idx_col} ON {schema['table_name']}({idx_col});\n"
        
        output_path = self.output_dir / f'{dataset_name}_schema.sql'
        with open(output_path, 'w') as f:
            f.write(sql)
        
        print(f"✓ Exported SQL schema: {output_path}")
        return sql


def main():
    """Example usage of the Data Engineering Agent."""
    print("=" * 70)
    print("Data Engineering AI Agent")
    print("=" * 70)
    print()
    
    # Initialize the agent
    agent = DataEngineeringAgent(output_dir="output")
    
    print("Agent initialized. Ready to process your data!")
    print()
    print("Example usage:")
    print("  1. Load data: agent.load_data('path/to/file.csv', 'dataset_name')")
    print("  2. Profile: agent.profile_dataset('dataset_name')")
    print("  3. Schema: agent.suggest_schema('dataset_name')")
    print("  4. Relationships: agent.discover_relationships()")
    print("  5. Report: agent.generate_architecture_report('markdown')")
    print()


if __name__ == "__main__":
    main()
