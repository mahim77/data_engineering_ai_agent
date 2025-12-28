"""
Data Engineering AI Agent - Streamlit Dashboard
Interactive web app for data profiling, visualization, and architecture analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import json
from pathlib import Path
from llm_agent import LLMDataEngineeringAgent
import io

# Page configuration
st.set_page_config(
    page_title="Data Engineering AI Agent",
    page_icon="🔧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 3.5rem;
        font-weight: 800;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin-bottom: 0.5rem;
        padding: 1rem;
        letter-spacing: 2px;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
    }
    .subtitle {
        text-align: center;
        color: #6c757d;
        font-size: 1.2rem;
        margin-bottom: 2rem;
        font-weight: 300;
        font-style: italic;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .quality-score-high {
        color: #2ecc71;
        font-weight: bold;
    }
    .quality-score-medium {
        color: #f39c12;
        font-weight: bold;
    }
    .quality-score-low {
        color: #e74c3c;
        font-weight: bold;
    }
    .header-badge {
        display: inline-block;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 0.3rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 600;
        margin: 0 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = LLMDataEngineeringAgent(output_dir="output", model="llama3.2")
if 'datasets_loaded' not in st.session_state:
    st.session_state.datasets_loaded = []
if 'current_dataset' not in st.session_state:
    st.session_state.current_dataset = None

def get_quality_class(score):
    """Return CSS class based on quality score."""
    if score >= 90:
        return "quality-score-high"
    elif score >= 70:
        return "quality-score-medium"
    else:
        return "quality-score-low"

def create_quality_gauge(score, title="Data Quality Score"):
    """Create a gauge chart for quality score."""
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=score,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': title, 'font': {'size': 24}},
        delta={'reference': 90, 'increasing': {'color': "green"}},
        gauge={
            'axis': {'range': [0, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "darkblue"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 50], 'color': '#ffcccc'},
                {'range': [50, 70], 'color': '#ffffcc'},
                {'range': [70, 90], 'color': '#ccffcc'},
                {'range': [90, 100], 'color': '#99ff99'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 95
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=60, b=20)
    )
    return fig

def create_column_quality_chart(profile):
    """Create a chart showing quality metrics per column."""
    columns_data = []
    for col_name, col_info in profile['columns'].items():
        columns_data.append({
            'Column': col_name,
            'Completeness': 100 - col_info['null_percentage'],
            'Uniqueness': col_info['unique_percentage'],
            'Type': col_info['inferred_type']
        })
    
    df = pd.DataFrame(columns_data)
    
    fig = make_subplots(
        rows=1, cols=2,
        subplot_titles=('Completeness by Column', 'Uniqueness by Column'),
        specs=[[{"type": "bar"}, {"type": "bar"}]]
    )
    
    fig.add_trace(
        go.Bar(x=df['Column'], y=df['Completeness'], name='Completeness',
               marker_color='lightblue'),
        row=1, col=1
    )
    
    fig.add_trace(
        go.Bar(x=df['Column'], y=df['Uniqueness'], name='Uniqueness',
               marker_color='lightgreen'),
        row=1, col=2
    )
    
    fig.update_xaxes(title_text="Columns", row=1, col=1, tickangle=45)
    fig.update_xaxes(title_text="Columns", row=1, col=2, tickangle=45)
    fig.update_yaxes(title_text="Percentage (%)", row=1, col=1)
    fig.update_yaxes(title_text="Percentage (%)", row=1, col=2)
    
    fig.update_layout(
        height=400,
        showlegend=False,
        margin=dict(l=50, r=50, t=80, b=100)
    )
    
    return fig

def create_data_type_distribution(profile):
    """Create a pie chart showing data type distribution."""
    stats = profile['statistics']
    
    type_counts = {
        'Numeric': stats['numeric_columns'],
        'Categorical': stats['categorical_columns'],
        'DateTime': stats['datetime_columns']
    }
    
    fig = px.pie(
        values=list(type_counts.values()),
        names=list(type_counts.keys()),
        title='Column Type Distribution',
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    
    fig.update_layout(height=400)
    return fig

def create_missing_values_heatmap(df):
    """Create a heatmap showing missing value patterns."""
    missing_data = df.isnull().astype(int)
    
    if missing_data.sum().sum() == 0:
        return None
    
    fig = px.imshow(
        missing_data.T,
        labels=dict(x="Row Index", y="Columns", color="Missing"),
        aspect="auto",
        color_continuous_scale=['lightblue', 'red'],
        title="Missing Values Pattern (Red = Missing)"
    )
    
    fig.update_layout(height=400)
    return fig

def create_numeric_distributions(df, profile):
    """Create distribution plots for numeric columns."""
    numeric_cols = df.select_dtypes(include=['number']).columns[:6]  # Limit to 6
    
    if len(numeric_cols) == 0:
        return None
    
    n_cols = min(3, len(numeric_cols))
    n_rows = (len(numeric_cols) + n_cols - 1) // n_cols
    
    fig = make_subplots(
        rows=n_rows, cols=n_cols,
        subplot_titles=[col for col in numeric_cols]
    )
    
    for idx, col in enumerate(numeric_cols):
        row = idx // n_cols + 1
        col_pos = idx % n_cols + 1
        
        fig.add_trace(
            go.Histogram(x=df[col], name=col, showlegend=False,
                        marker_color='lightblue'),
            row=row, col=col_pos
        )
    
    fig.update_layout(
        height=300 * n_rows,
        title_text="Numeric Column Distributions",
        showlegend=False
    )
    
    return fig

def create_relationship_network(relationships):
    """Create a network diagram showing relationships."""
    if not relationships:
        return None
    
    # Create nodes and edges
    nodes = set()
    edges = []
    
    for rel in relationships:
        nodes.add(rel['from_dataset'])
        nodes.add(rel['to_dataset'])
        edges.append({
            'source': rel['from_dataset'],
            'target': rel['to_dataset'],
            'type': rel['relationship_type'],
            'confidence': rel['confidence']
        })
    
    # Create simple visualization
    node_list = list(nodes)
    node_x = [i for i in range(len(node_list))]
    node_y = [0 if i % 2 == 0 else 1 for i in range(len(node_list))]
    
    fig = go.Figure()
    
    # Add edges
    for edge in edges:
        src_idx = node_list.index(edge['source'])
        tgt_idx = node_list.index(edge['target'])
        
        color = 'green' if edge['confidence'] == 'high' else 'orange' if edge['confidence'] == 'medium' else 'red'
        
        fig.add_trace(go.Scatter(
            x=[node_x[src_idx], node_x[tgt_idx]],
            y=[node_y[src_idx], node_y[tgt_idx]],
            mode='lines',
            line=dict(color=color, width=2),
            hovertext=f"{edge['type']} ({edge['confidence']} confidence)",
            showlegend=False
        ))
    
    # Add nodes
    fig.add_trace(go.Scatter(
        x=node_x,
        y=node_y,
        mode='markers+text',
        marker=dict(size=30, color='lightblue', line=dict(width=2, color='darkblue')),
        text=node_list,
        textposition="top center",
        textfont=dict(size=12, color='black'),
        showlegend=False
    ))
    
    fig.update_layout(
        title="Dataset Relationships",
        xaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        yaxis=dict(showgrid=False, zeroline=False, showticklabels=False),
        height=400,
        hovermode='closest'
    )
    
    return fig

# Main app
st.markdown('<p class="main-header">🚀 Data Engineering AI Agent</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Intelligent Data Profiling, Architecture & Quality Analysis <span class="header-badge">✨ AI-Powered</span> <span class="header-badge">🆓 100% Free</span></p>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("📁 Data Upload")
    
    uploaded_files = st.file_uploader(
        "Upload your datasets",
        type=['csv', 'xlsx', 'xls', 'json', 'parquet'],
        accept_multiple_files=True,
        help="Supports CSV, Excel, JSON, and Parquet formats"
    )
    
    if uploaded_files:
        for uploaded_file in uploaded_files:
            dataset_name = Path(uploaded_file.name).stem
            
            if dataset_name not in st.session_state.datasets_loaded:
                try:
                    # Read file based on extension
                    ext = Path(uploaded_file.name).suffix.lower()
                    
                    if ext == '.csv':
                        df = pd.read_csv(uploaded_file)
                    elif ext in ['.xlsx', '.xls']:
                        df = pd.read_excel(uploaded_file)
                    elif ext == '.json':
                        df = pd.read_json(uploaded_file)
                    elif ext == '.parquet':
                        df = pd.read_parquet(uploaded_file)
                    
                    # Store in agent
                    st.session_state.agent.datasets[dataset_name] = df
                    st.session_state.datasets_loaded.append(dataset_name)
                    st.success(f"✓ Loaded: {dataset_name}")
                    
                except Exception as e:
                    st.error(f"✗ Error loading {uploaded_file.name}: {str(e)}")
    
    st.markdown("---")
    
    # Dataset selector
    if st.session_state.datasets_loaded:
        st.header("📊 Select Dataset")
        selected_dataset = st.selectbox(
            "Choose a dataset to analyze",
            options=st.session_state.datasets_loaded
        )
        st.session_state.current_dataset = selected_dataset
        
        st.markdown("---")
        
        # Actions
        st.header("⚙️ Actions")
        
        if st.button("🔍 Profile Dataset", use_container_width=True):
            with st.spinner("Profiling dataset..."):
                st.session_state.agent.profile_dataset(selected_dataset)
                st.success("✓ Profiling complete!")
                st.rerun()
        
        if st.button("🏗️ Generate Schema", use_container_width=True):
            with st.spinner("Generating schema..."):
                st.session_state.agent.suggest_schema(selected_dataset)
                st.success("✓ Schema generated!")
                st.rerun()
        
        if len(st.session_state.datasets_loaded) > 1:
            if st.button("🔗 Discover Relationships", use_container_width=True):
                with st.spinner("Discovering relationships..."):
                    st.session_state.agent.discover_relationships()
                    st.success("✓ Relationships discovered!")
                    st.rerun()
        
        if st.button("📄 Generate Report", use_container_width=True):
            with st.spinner("Generating report..."):
                report_path = st.session_state.agent.generate_architecture_report('markdown')
                st.success(f"✓ Report saved to: {report_path}")
    else:
        st.info("👆 Upload datasets to get started")

# Main content area
if st.session_state.current_dataset:
    dataset_name = st.session_state.current_dataset
    agent = st.session_state.agent
    df = agent.datasets[dataset_name]
    
    # Tabs for different views
    tabs = st.tabs([
        "📊 Overview",
        "📈 Visualizations",
        "🎯 Data Quality",
        "🏗️ Schema",
        "🔗 Relationships",
        "🤖 AI Analysis",
        "📋 Raw Data"
    ])
    
    # TAB 1: Overview
    with tabs[0]:
        st.header(f"Dataset: {dataset_name}")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Rows", f"{len(df):,}")
        with col2:
            st.metric("Columns", len(df.columns))
        with col3:
            memory_mb = df.memory_usage(deep=True).sum() / 1024**2
            st.metric("Memory", f"{memory_mb:.2f} MB")
        with col4:
            duplicates = df.duplicated().sum()
            st.metric("Duplicates", duplicates)
        
        st.markdown("---")
        
        # Basic info
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Column Information")
            col_info = []
            for col in df.columns:
                col_info.append({
                    'Column': col,
                    'Type': str(df[col].dtype),
                    'Non-Null': df[col].count(),
                    'Null': df[col].isna().sum(),
                    'Unique': df[col].nunique()
                })
            st.dataframe(pd.DataFrame(col_info), use_container_width=True)
        
        with col2:
            st.subheader("Quick Statistics")
            st.dataframe(df.describe(), use_container_width=True)
    
    # TAB 2: Visualizations
    with tabs[1]:
        st.header("📈 Data Visualizations")
        
        # Data type distribution
        if dataset_name in agent.profiles:
            profile = agent.profiles[dataset_name]
            
            col1, col2 = st.columns(2)
            
            with col1:
                type_dist_fig = create_data_type_distribution(profile)
                st.plotly_chart(type_dist_fig, use_container_width=True)
            
            with col2:
                quality_fig = create_column_quality_chart(profile)
                st.plotly_chart(quality_fig, use_container_width=True)
            
            # Missing values heatmap
            missing_fig = create_missing_values_heatmap(df)
            if missing_fig:
                st.plotly_chart(missing_fig, use_container_width=True)
            else:
                st.success("🎉 No missing values detected!")
            
            # Numeric distributions
            numeric_fig = create_numeric_distributions(df, profile)
            if numeric_fig:
                st.plotly_chart(numeric_fig, use_container_width=True)
        else:
            st.info("👈 Profile the dataset first to see visualizations")
    
    # TAB 3: Data Quality
    with tabs[2]:
        st.header("🎯 Data Quality Assessment")
        
        if dataset_name in agent.profiles:
            profile = agent.profiles[dataset_name]
            quality = profile['data_quality']
            
            # Quality score gauge
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                quality_gauge = create_quality_gauge(quality['completeness_score'])
                st.plotly_chart(quality_gauge, use_container_width=True)
            
            st.markdown("---")
            
            # Quality metrics
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    "Completeness Score",
                    f"{quality['completeness_score']:.2f}%",
                    help="Percentage of non-null values in the dataset"
                )
            
            with col2:
                st.metric(
                    "Duplicate Rate",
                    f"{quality['duplicate_rate']:.2f}%",
                    help="Percentage of duplicate rows"
                )
            
            with col3:
                st.metric(
                    "Total Null Cells",
                    f"{quality['total_null_cells']:,}",
                    help="Total number of missing values"
                )
            
            st.markdown("---")
            
            # Quality issues
            if quality['quality_issues']:
                st.subheader("⚠️ Quality Issues Detected")
                for issue in quality['quality_issues']:
                    st.warning(issue)
            else:
                st.success("✅ No major quality issues detected!")
            
            st.markdown("---")
            
            # Column-level quality
            st.subheader("Column-level Quality Metrics")
            
            quality_data = []
            for col_name, col_info in profile['columns'].items():
                quality_class = get_quality_class(100 - col_info['null_percentage'])
                quality_data.append({
                    'Column': col_name,
                    'Type': col_info['inferred_type'],
                    'Completeness (%)': f"{100 - col_info['null_percentage']:.2f}",
                    'Null Count': col_info['null_count'],
                    'Unique (%)': f"{col_info['unique_percentage']:.2f}",
                    'Quality': '🟢' if 100 - col_info['null_percentage'] >= 90 else '🟡' if 100 - col_info['null_percentage'] >= 70 else '🔴'
                })
            
            st.dataframe(pd.DataFrame(quality_data), use_container_width=True, hide_index=True)
            
        else:
            st.info("👈 Profile the dataset first to see quality metrics")
    
    # TAB 4: Schema
    with tabs[3]:
        st.header("🏗️ Suggested Database Schema")
        
        if dataset_name in agent.schema_suggestions:
            schema = agent.schema_suggestions[dataset_name]
            
            # Schema overview
            col1, col2, col3 = st.columns(3)
            
            with col1:
                pk = schema.get('primary_key', 'None detected')
                st.metric("Primary Key", pk)
            
            with col2:
                st.metric("Indexes Suggested", len(schema.get('indexes', [])))
            
            with col3:
                st.metric("Constraints", len(schema.get('constraints', [])))
            
            st.markdown("---")
            
            # Column schema
            st.subheader("Column Definitions")
            schema_data = []
            for col in schema['columns']:
                schema_data.append({
                    'Column Name': col['name'],
                    'SQL Type': col['sql_type'],
                    'Nullable': '✓' if col['nullable'] else '✗',
                    'Unique': '✓' if col['unique'] else '✗',
                    'Inferred Type': col['inferred_type']
                })
            
            st.dataframe(pd.DataFrame(schema_data), use_container_width=True, hide_index=True)
            
            st.markdown("---")
            
            # Indexes
            if schema.get('indexes'):
                st.subheader("📑 Recommended Indexes")
                for idx in schema['indexes']:
                    st.code(f"CREATE INDEX idx_{dataset_name}_{idx} ON {dataset_name}({idx});", language="sql")
            
            # Constraints
            if schema.get('constraints'):
                st.subheader("🔒 Suggested Constraints")
                for constraint in schema['constraints']:
                    if constraint['type'] == 'CHECK':
                        st.code(f"ALTER TABLE {dataset_name} ADD CONSTRAINT chk_{constraint['column']} CHECK ({constraint['condition']});", language="sql")
                    else:
                        st.info(f"{constraint['type']} constraint on column: {constraint['column']}")
            
            st.markdown("---")
            
            # SQL Export
            st.subheader("💾 Export SQL Schema")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                if st.button("PostgreSQL", use_container_width=True):
                    sql = agent.export_sql_schema(dataset_name, 'postgresql')
                    st.code(sql, language="sql")
                    st.download_button(
                        "Download SQL",
                        sql,
                        file_name=f"{dataset_name}_postgresql.sql",
                        mime="text/plain"
                    )
            
        else:
            st.info("👈 Generate schema first to see suggestions")
    # TAB 5: Relationships
    with tabs[4]:
        st.header("🔗 Dataset Relationships")
        
        if agent.relationships:
            # Relationship network
            network_fig = create_relationship_network(agent.relationships)
            if network_fig:
                st.plotly_chart(network_fig, use_container_width=True)
            
            st.markdown("---")
            
            # Relationship table
            st.subheader("Discovered Relationships")
            
            rel_data = []
            for rel in agent.relationships:
                rel_data.append({
                    'From': f"{rel['from_dataset']}.{rel['from_column']}",
                    'To': f"{rel['to_dataset']}.{rel['to_column']}",
                    'Type': rel['relationship_type'],
                    'Confidence': rel['confidence'].upper(),
                    'Overlap (%)': f"{rel['overlap_percentage']:.2f}",
                    'Name Match': '✓' if rel['name_similarity'] else '✗'
                })
            
            df_rel = pd.DataFrame(rel_data)
            
            # Filter options
            confidence_filter = st.multiselect(
                "Filter by Confidence",
                options=['HIGH', 'MEDIUM', 'LOW'],
                default=['HIGH', 'MEDIUM', 'LOW']
            )
            
            filtered_df = df_rel[df_rel['Confidence'].isin(confidence_filter)]
            st.dataframe(filtered_df, use_container_width=True, hide_index=True)
            
            # Statistics
            st.markdown("---")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                high_conf = len([r for r in agent.relationships if r['confidence'] == 'high'])
                st.metric("High Confidence", high_conf)
            
            with col2:
                medium_conf = len([r for r in agent.relationships if r['confidence'] == 'medium'])
                st.metric("Medium Confidence", medium_conf)
            
            with col3:
                low_conf = len([r for r in agent.relationships if r['confidence'] == 'low'])
                st.metric("Low Confidence", low_conf)
            
        else:
            st.info("👈 Discover relationships first (requires 2+ datasets)")
    
    # TAB 6: AI Analysis
    with tabs[5]:
        st.header("🤖 AI-Powered Analysis")
        
        if not agent.llm_available:
            st.warning("⚠️ Ollama LLM not available - AI features disabled")
            st.info("""
            To enable AI analysis:
            1. Install Ollama from https://ollama.ai/download
            2. Run: `ollama pull llama3.2`
            3. Restart this app
            """)
        else:
            st.success(f"✅ AI powered by local Ollama ({agent.model}) - 100% Free!")
            
            if dataset_name not in agent.profiles:
                st.info("👈 Profile the dataset first to see AI analysis")
            else:
                # AI Analysis sections
                ai_tabs = st.tabs([
                    "💡 Smart Recommendations",
                    "🔍 Column Analysis",
                    "🔒 PII Detection",
                    "📖 Data Dictionary",
                    "💬 Ask Questions",
                    "⚠️ Quality Issues"
                ])
                
                # AI TAB 1: Smart Recommendations
                with ai_tabs[0]:
                    st.subheader("AI-Generated Recommendations")
                    
                    if st.button("🧠 Generate Smart Recommendations", use_container_width=True):
                        with st.spinner("AI is analyzing your data architecture..."):
                            recommendations = agent.generate_smart_recommendations(dataset_name)
                            st.session_state[f'{dataset_name}_recommendations'] = recommendations
                    
                    if f'{dataset_name}_recommendations' in st.session_state:
                        st.markdown(st.session_state[f'{dataset_name}_recommendations'])
                
                # AI TAB 2: Column Analysis
                with ai_tabs[1]:
                    st.subheader("Semantic Column Analysis")
                    
                    selected_column = st.selectbox(
                        "Select a column to analyze",
                        options=df.columns.tolist()
                    )
                    
                    if st.button("🔬 Analyze Column", use_container_width=True):
                        with st.spinner(f"AI is analyzing '{selected_column}'..."):
                            insights = agent.analyze_column_semantics(dataset_name, selected_column)
                            st.session_state[f'{dataset_name}_{selected_column}_insights'] = insights
                    
                    if f'{dataset_name}_{selected_column}_insights' in st.session_state:
                        insights = st.session_state[f'{dataset_name}_{selected_column}_insights']
                        
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Column", insights['column_name'])
                            st.metric("Semantic Type", insights['semantic_type'])
                        with col2:
                            st.metric("Null %", f"{insights['basic_profile']['null_percentage']:.2f}%")
                            st.metric("Unique %", f"{insights['basic_profile']['unique_percentage']:.2f}%")
                        
                        st.markdown("---")
                        st.markdown("**AI Insights:**")
                        st.markdown(insights['llm_insights'])
                
                # AI TAB 3: PII Detection
                with ai_tabs[2]:
                    st.subheader("Personally Identifiable Information (PII) Detection")
                    
                    if st.button("🔐 Detect PII Columns", use_container_width=True):
                        with st.spinner("AI is scanning for PII..."):
                            pii_columns = agent.detect_pii_columns(dataset_name)
                            st.session_state[f'{dataset_name}_pii'] = pii_columns
                    
                    if f'{dataset_name}_pii' in st.session_state:
                        pii_columns = st.session_state[f'{dataset_name}_pii']
                        
                        if pii_columns:
                            st.warning(f"⚠️ Found {len(pii_columns)} columns with potential PII:")
                            
                            for col in pii_columns:
                                st.error(f"🔒 **{col}** - Requires encryption/masking for compliance")
                            
                            st.markdown("---")
                            st.info("""
                            **Recommendations:**
                            - Encrypt these columns at rest
                            - Implement access controls
                            - Consider data masking for non-production environments
                            - Ensure GDPR/CCPA compliance
                            """)
                        else:
                            st.success("✅ No PII detected in this dataset")
                
                # AI TAB 4: Data Dictionary
                with ai_tabs[3]:
                    st.subheader("AI-Generated Data Dictionary")
                    
                    if st.button("📚 Generate Data Dictionary", use_container_width=True):
                        with st.spinner("AI is creating business-friendly descriptions..."):
                            data_dict = agent.generate_data_dictionary(dataset_name)
                            st.session_state[f'{dataset_name}_dict'] = data_dict
                    
                    if f'{dataset_name}_dict' in st.session_state:
                        data_dict = st.session_state[f'{dataset_name}_dict']
                        
                        st.markdown("**Business-Friendly Column Descriptions:**")
                        
                        dict_data = []
                        for col, desc in data_dict.items():
                            dict_data.append({
                                'Column Name': col,
                                'Description': desc
                            })
                        
                        st.dataframe(pd.DataFrame(dict_data), use_container_width=True, hide_index=True)
                        
                        # Download option
                        dict_json = json.dumps(data_dict, indent=2)
                        st.download_button(
                            "📥 Download Data Dictionary (JSON)",
                            dict_json,
                            file_name=f"{dataset_name}_data_dictionary.json",
                            mime="application/json"
                        )
                
                # AI TAB 5: Ask Questions
                with ai_tabs[4]:
                    st.subheader("Ask AI About Your Data")
                    
                    # Predefined questions
                    st.markdown("**Quick Questions:**")
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        if st.button("What are the main quality issues?", use_container_width=True):
                            st.session_state['current_question'] = "What are the main data quality issues?"
                        if st.button("Which columns should I index?", use_container_width=True):
                            st.session_state['current_question'] = "Which columns should I index for better performance?"
                    
                    with col2:
                        if st.button("Is this data analytics-ready?", use_container_width=True):
                            st.session_state['current_question'] = "Is this data suitable for analytics?"
                        if st.button("What normalization is needed?", use_container_width=True):
                            st.session_state['current_question'] = "What database normalization should I apply?"
                    
                    st.markdown("---")
                    
                    # Custom question
                    custom_question = st.text_input("Or ask your own question:", placeholder="e.g., What patterns do you see in this data?")
                    
                    if st.button("🤔 Ask AI", use_container_width=True) and custom_question:
                        st.session_state['current_question'] = custom_question
                    
                    # Show answer
                    if 'current_question' in st.session_state:
                        question = st.session_state['current_question']
                        with st.spinner("AI is thinking..."):
                            answer = agent.ask_about_data(dataset_name, question)
                        
                        st.markdown(f"**Q:** {question}")
                        st.markdown("---")
                        st.markdown(f"**A:** {answer}")
                
                # AI TAB 6: Quality Issues
                with ai_tabs[5]:
                    st.subheader("AI Quality Issue Analysis")
                    
                    if st.button("🔍 Analyze Quality Issues", use_container_width=True):
                        with st.spinner("AI is performing deep quality analysis..."):
                            analysis = agent.explain_quality_issues(dataset_name)
                            st.session_state[f'{dataset_name}_quality_analysis'] = analysis
                    
                    if f'{dataset_name}_quality_analysis' in st.session_state:
                        st.markdown(st.session_state[f'{dataset_name}_quality_analysis'])
    
    # TAB 7: Raw Data
    with tabs[6]:
        st.header("📋 Raw Data Preview")
        
        # Search and filter
        search = st.text_input("🔍 Search in data", "")
        
        if search:
            mask = df.astype(str).apply(lambda x: x.str.contains(search, case=False, na=False)).any(axis=1)
            filtered_df = df[mask]
            st.write(f"Found {len(filtered_df)} matching rows")
        else:
            filtered_df = df
        
        # Display options
        col1, col2 = st.columns([3, 1])
        with col1:
            show_rows = st.slider("Rows to display", 5, min(100, len(filtered_df)), 10)
        with col2:
            st.write(f"Total rows: {len(df):,}")
        
        st.dataframe(filtered_df.head(show_rows), use_container_width=True)
        
        # Download option
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            "📥 Download as CSV",
            csv,
            file_name=f"{dataset_name}_export.csv",
            mime="text/csv"
        )

else:
    # Welcome screen
    st.markdown("""
    ## Welcome to the Data Engineering AI Agent! 👋
    
    This intelligent tool helps you:
    
    - 📊 **Profile your data** - Get comprehensive statistics and insights
    - 🎯 **Assess data quality** - Identify issues and get quality scores
    - 🏗️ **Design schemas** - Automatic database schema suggestions
    - 🔗 **Discover relationships** - Find connections between datasets
    - 📈 **Visualize patterns** - Interactive charts and graphs
    - 📄 **Generate reports** - Export documentation and SQL scripts
    
    ### Getting Started:
    
    1. **Upload your datasets** using the sidebar (CSV, Excel, JSON, or Parquet)
    2. **Select a dataset** from the dropdown
    3. **Profile and analyze** using the action buttons
    4. **Explore the tabs** to see visualizations, quality metrics, and more!
    
    ### Supported Formats:
    - CSV (`.csv`)
    - Excel (`.xlsx`, `.xls`)
    - JSON (`.json`)
    - Parquet (`.parquet`)
    
    ---
    
    👈 **Upload your first dataset to begin!**
    """)
    
    # Show sample data option
    st.markdown("---")
    st.subheader("Or try with sample data:")
    
    if st.button("🎲 Load Sample Datasets"):
        import os
        if os.path.exists('sample_data'):
            try:
                sample_files = [
                    ('sample_data/customers.csv', 'customers'),
                    ('sample_data/orders.csv', 'orders'),
                    ('sample_data/products.csv', 'products'),
                ]
                
                for file_path, name in sample_files:
                    if os.path.exists(file_path):
                        df = pd.read_csv(file_path)
                        st.session_state.agent.datasets[name] = df
                        st.session_state.datasets_loaded.append(name)
                
                st.success(f"✓ Loaded {len(sample_files)} sample datasets!")
                st.rerun()
            except Exception as e:
                st.error(f"Error loading sample data: {e}")
        else:
            st.warning("Sample data not found. Run `python generate_sample_data.py` first.")

# Footer
st.markdown("---")
st.markdown("""
    <div style='text-align: center; color: gray; padding: 1rem;'>
        Data Engineering AI Agent | Built with Streamlit | 🔧 Powered by AI
    </div>
""", unsafe_allow_html=True)
