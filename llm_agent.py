"""
LLM-Enhanced Data Engineering Agent
Uses local Ollama LLM for intelligent data analysis with zero API costs
"""

import requests
import json
from typing import Dict, List, Optional, Any
from data_engineering_agent import DataEngineeringAgent


class LLMDataEngineeringAgent(DataEngineeringAgent):
    """
    Enhanced Data Engineering Agent with local LLM capabilities.
    Uses Ollama for intelligent analysis without API costs.
    """
    
    def __init__(self, output_dir: str = "output", ollama_url: str = "http://localhost:11434", model: str = "llama3.2"):
        """
        Initialize the LLM-enhanced agent.
        
        Args:
            output_dir: Directory for output files
            ollama_url: Ollama server URL (default: localhost)
            model: Ollama model to use (llama3.2, mistral, phi, etc.)
        """
        super().__init__(output_dir)
        self.ollama_url = ollama_url
        self.model = model
        self.llm_available = self._check_ollama()
        
    def _check_ollama(self) -> bool:
        """Check if Ollama is running and accessible."""
        try:
            response = requests.get(f"{self.ollama_url}/api/tags", timeout=2)
            if response.status_code == 200:
                print(f"✓ Ollama connected ({self.model})")
                return True
        except:
            print("⚠ Ollama not available - falling back to rule-based analysis")
            print("  Install: https://ollama.ai/download")
            print(f"  Then run: ollama pull {self.model}")
        return False
    
    def _call_llm(self, prompt: str, system: str = "") -> str:
        """Call Ollama LLM with a prompt."""
        if not self.llm_available:
            return ""
        
        try:
            payload = {
                "model": self.model,
                "prompt": prompt,
                "system": system,
                "stream": False,
                "options": {
                    "temperature": 0.3,
                    "top_p": 0.9
                }
            }
            
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json=payload,
                timeout=120  # Increased timeout for first model load
            )
            
            if response.status_code == 200:
                return response.json().get('response', '')
        except Exception as e:
            print(f"LLM call failed: {e}")
        
        return ""
    
    def analyze_column_semantics(self, dataset_name: str, column_name: str) -> Dict[str, Any]:
        """
        Use LLM to understand the semantic meaning of a column.
        
        Args:
            dataset_name: Name of the dataset
            column_name: Name of the column to analyze
            
        Returns:
            Dictionary with semantic insights
        """
        if dataset_name not in self.datasets:
            raise ValueError(f"Dataset '{dataset_name}' not found")
        
        df = self.datasets[dataset_name]
        col = df[column_name]
        
        # Get basic profile
        if dataset_name not in self.profiles:
            self.profile_dataset(dataset_name)
        
        col_profile = self.profiles[dataset_name]['columns'][column_name]
        
        # Prepare context for LLM
        sample_values = col.dropna().head(10).tolist()
        
        prompt = f"""Analyze this database column and provide insights:

Column Name: {column_name}
Dataset: {dataset_name}
Data Type: {col_profile['dtype']}
Sample Values: {sample_values[:5]}
Unique Values: {col_profile['unique_count']}
Null Percentage: {col_profile['null_percentage']:.1f}%

Based on the column name and sample values, answer:
1. What is the semantic meaning/purpose of this column?
2. What type of data does it contain (PII, metric, dimension, etc.)?
3. Are there any data quality concerns from the samples?
4. What would be a good business-friendly description?

Provide a brief, focused analysis."""

        system = "You are a data engineering expert analyzing database schemas. Be concise and practical."
        
        llm_response = self._call_llm(prompt, system)
        
        return {
            'column_name': column_name,
            'basic_profile': col_profile,
            'llm_insights': llm_response if llm_response else "LLM not available",
            'semantic_type': col_profile['inferred_type']
        }
    
    def generate_smart_recommendations(self, dataset_name: str) -> str:
        """
        Use LLM to generate intelligent recommendations for the dataset.
        
        Args:
            dataset_name: Name of the dataset
            
        Returns:
            LLM-generated recommendations
        """
        if dataset_name not in self.profiles:
            self.profile_dataset(dataset_name)
        
        profile = self.profiles[dataset_name]
        quality = profile['data_quality']
        
        # Prepare context
        column_summary = []
        for col_name, col_info in list(profile['columns'].items())[:20]:  # Limit to 20 cols
            column_summary.append(
                f"- {col_name}: {col_info['inferred_type']}, "
                f"{col_info['null_percentage']:.1f}% null, "
                f"{col_info['unique_percentage']:.1f}% unique"
            )
        
        prompt = f"""Analyze this dataset and provide data engineering recommendations:

Dataset: {dataset_name}
Rows: {profile['basic_info']['rows']}
Columns: {profile['basic_info']['columns']}
Data Quality Score: {quality['completeness_score']:.1f}%
Duplicate Rate: {quality['duplicate_rate']:.1f}%

Column Summary:
{chr(10).join(column_summary[:15])}

Quality Issues:
{chr(10).join(quality['quality_issues']) if quality['quality_issues'] else 'None detected'}

Provide 5-7 specific, actionable recommendations for:
1. Data quality improvements
2. Schema optimization
3. Indexing strategy
4. Data governance (PII, compliance)
5. Performance considerations

Be concise and practical."""

        system = "You are a senior data engineer providing architectural guidance. Focus on actionable recommendations."
        
        return self._call_llm(prompt, system) or "LLM not available - using rule-based recommendations"
    
    def explain_relationship(self, relationship: Dict) -> str:
        """
        Use LLM to explain a discovered relationship in business terms.
        
        Args:
            relationship: Relationship dictionary from discover_relationships()
            
        Returns:
            Human-friendly explanation
        """
        prompt = f"""Explain this database relationship in simple business terms:

From: {relationship['from_dataset']}.{relationship['from_column']}
To: {relationship['to_dataset']}.{relationship['to_column']}
Type: {relationship['relationship_type']}
Confidence: {relationship['confidence']}
Data Overlap: {relationship['overlap_percentage']:.1f}%

Provide:
1. A one-sentence business explanation
2. What this relationship likely represents
3. How it should be used in queries/joins

Keep it brief and practical."""

        system = "You are a data analyst explaining database relationships to business users."
        
        return self._call_llm(prompt, system) or f"Potential {relationship['relationship_type']} relationship"
    
    def generate_data_dictionary(self, dataset_name: str) -> Dict[str, str]:
        """
        Use LLM to generate business-friendly column descriptions.
        
        Args:
            dataset_name: Name of the dataset
            
        Returns:
            Dictionary mapping column names to descriptions
        """
        if dataset_name not in self.datasets:
            raise ValueError(f"Dataset '{dataset_name}' not found")
        
        if dataset_name not in self.profiles:
            self.profile_dataset(dataset_name)
        
        df = self.datasets[dataset_name]
        profile = self.profiles[dataset_name]
        data_dict = {}
        
        # Process columns in batches
        columns = list(df.columns)[:20]  # Limit to 20 columns
        
        for col in columns:
            col_profile = profile['columns'][col]
            sample_values = df[col].dropna().head(5).tolist()
            
            prompt = f"""Generate a business-friendly description for this column:

Column: {col}
Type: {col_profile['inferred_type']}
Sample Values: {sample_values}

Provide a single concise sentence (10-20 words) describing what this column contains and its purpose."""

            system = "You are writing data dictionary entries. Be clear, concise, and business-focused."
            
            description = self._call_llm(prompt, system)
            data_dict[col] = description.strip() if description else f"{col_profile['inferred_type']} field"
        
        return data_dict
    
    def ask_about_data(self, dataset_name: str, question: str) -> str:
        """
        Ask natural language questions about your data.
        
        Args:
            dataset_name: Name of the dataset
            question: Natural language question
            
        Returns:
            LLM-generated answer based on data profile
        """
        if dataset_name not in self.profiles:
            self.profile_dataset(dataset_name)
        
        profile = self.profiles[dataset_name]
        
        # Create concise data summary
        summary = {
            'rows': profile['basic_info']['rows'],
            'columns': profile['basic_info']['columns'],
            'quality_score': profile['data_quality']['completeness_score'],
            'column_types': profile['statistics'],
            'issues': profile['data_quality']['quality_issues'][:5]
        }
        
        prompt = f"""Based on this dataset profile, answer the user's question:

Dataset: {dataset_name}
{json.dumps(summary, indent=2)}

User Question: {question}

Provide a clear, data-driven answer based on the profile information above."""

        system = "You are a data analyst answering questions about dataset characteristics. Use only the provided profile data."
        
        return self._call_llm(prompt, system) or "LLM not available"
    
    def detect_pii_columns(self, dataset_name: str) -> List[str]:
        """
        Use LLM to detect columns that might contain PII (Personally Identifiable Information).
        
        Args:
            dataset_name: Name of the dataset
            
        Returns:
            List of column names that likely contain PII
        """
        if dataset_name not in self.datasets:
            raise ValueError(f"Dataset '{dataset_name}' not found")
        
        df = self.datasets[dataset_name]
        column_names = list(df.columns)
        
        # Get sample data for each column
        column_info = []
        for col in column_names:
            samples = df[col].dropna().head(3).astype(str).tolist()
            column_info.append(f"{col}: {samples}")
        
        prompt = f"""Identify which columns contain Personally Identifiable Information (PII):

Columns and samples:
{chr(10).join(column_info[:30])}  

Return ONLY a JSON array of column names that contain PII (names, emails, phone, SSN, addresses, etc.).
Example: ["email", "customer_name", "phone_number"]

JSON array:"""

        system = "You are a data privacy expert identifying PII in datasets. Return only valid JSON."
        
        response = self._call_llm(prompt, system)
        
        try:
            # Extract JSON from response
            if '[' in response and ']' in response:
                start = response.index('[')
                end = response.rindex(']') + 1
                pii_columns = json.loads(response[start:end])
                return [col for col in pii_columns if col in column_names]
        except:
            pass
        
        # Fallback to rule-based detection
        pii_keywords = ['email', 'phone', 'ssn', 'name', 'address', 'dob', 'birth', 'passport']
        return [col for col in column_names if any(kw in col.lower() for kw in pii_keywords)]
    
    def explain_quality_issues(self, dataset_name: str) -> str:
        """
        Get LLM explanation of data quality issues and how to fix them.
        
        Args:
            dataset_name: Name of the dataset
            
        Returns:
            Detailed explanation and remediation steps
        """
        if dataset_name not in self.profiles:
            self.profile_dataset(dataset_name)
        
        profile = self.profiles[dataset_name]
        quality = profile['data_quality']
        
        # Find problematic columns
        problem_cols = []
        for col_name, col_info in profile['columns'].items():
            if col_info['null_percentage'] > 10:
                problem_cols.append(f"{col_name}: {col_info['null_percentage']:.1f}% missing")
        
        prompt = f"""Analyze these data quality issues and provide solutions:

Dataset: {dataset_name}
Overall Quality Score: {quality['completeness_score']:.1f}%
Duplicate Rows: {quality['duplicate_rate']:.1f}%

Columns with Missing Data:
{chr(10).join(problem_cols[:10]) if problem_cols else 'None'}

Detected Issues:
{chr(10).join(quality['quality_issues']) if quality['quality_issues'] else 'None'}

Provide:
1. Root cause analysis of the main issues
2. Specific remediation steps (SQL/Python code if applicable)
3. Prevention strategies for future data loads

Be practical and actionable."""

        system = "You are a data quality engineer providing remediation guidance."
        
        return self._call_llm(prompt, system) or "LLM not available"


def main():
    """Example usage of LLM-enhanced agent."""
    print("=" * 70)
    print("LLM-Enhanced Data Engineering Agent")
    print("=" * 70)
    print()
    
    # Initialize agent
    agent = LLMDataEngineeringAgent(output_dir="output", model="llama3.2")
    
    print("\nAgent initialized!")
    print()
    print("New LLM-powered features:")
    print("  1. agent.analyze_column_semantics(dataset, column)")
    print("  2. agent.generate_smart_recommendations(dataset)")
    print("  3. agent.explain_relationship(relationship)")
    print("  4. agent.generate_data_dictionary(dataset)")
    print("  5. agent.ask_about_data(dataset, question)")
    print("  6. agent.detect_pii_columns(dataset)")
    print("  7. agent.explain_quality_issues(dataset)")
    print()
    print("All original features are still available!")
    print()


if __name__ == "__main__":
    main()
