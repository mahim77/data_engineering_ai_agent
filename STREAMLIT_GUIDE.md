# How to Run the Streamlit App

## Installation

1. Install all dependencies:
```powershell
pip install -r requirements.txt
```

## Running the App

1. Navigate to the project directory:
```powershell
cd C:\Users\pancham1\data_arc
```

2. Run the Streamlit app:
```powershell
streamlit run streamlit_app.py
```

3. The app will automatically open in your default browser at `http://localhost:8501`

## Features

### 📁 File Upload
- Drag and drop multiple datasets
- Supports CSV, Excel, JSON, and Parquet formats
- Automatic dataset detection and loading

### 📊 Overview Tab
- Dataset dimensions (rows × columns)
- Memory usage statistics
- Duplicate detection
- Column information table
- Quick statistics

### 📈 Visualizations Tab
- Data type distribution pie chart
- Column quality metrics (completeness & uniqueness)
- Missing values heatmap
- Numeric column distribution histograms

### 🎯 Data Quality Tab
- **Quality Score Gauge** - Visual quality indicator (0-100%)
- Completeness score
- Duplicate rate metrics
- Quality issues detection
- Column-level quality breakdown with color coding:
  - 🟢 Green: ≥90% quality
  - 🟡 Yellow: 70-90% quality
  - 🔴 Red: <70% quality

### 🏗️ Schema Tab
- Suggested database schema
- Primary key recommendations
- SQL data type suggestions
- Index recommendations
- Constraint suggestions
- Export SQL DDL for PostgreSQL, MySQL, SQLite

### 🔗 Relationships Tab
- Visual relationship network diagram
- Relationship type classification (1-to-1, 1-to-many, many-to-many)
- Confidence scoring (high/medium/low)
- Filterable relationship table
- Overlap percentage metrics

### 📋 Raw Data Tab
- Data preview with search functionality
- Adjustable row display
- CSV export option

## Quick Test

Generate sample data and test the app:

```powershell
# Generate sample datasets
python generate_sample_data.py

# Run the app
streamlit run streamlit_app.py

# Click "Load Sample Datasets" button in the app
```

## Tips

- Upload multiple datasets to discover relationships
- Use the sidebar buttons to profile, generate schemas, and discover relationships
- Navigate between tabs to explore different aspects of your data
- Download generated reports and SQL schemas
- Search and filter data in the Raw Data tab
