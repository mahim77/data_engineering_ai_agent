# 🚀 Data Architect AI

> **AI-powered data profiling, architecture design, and quality analysis tool with 100% free local LLM integration**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B.svg)](https://streamlit.io)
[![Ollama](https://img.shields.io/badge/LLM-Ollama-purple.svg)](https://ollama.ai)

**Data Architect AI** is an intelligent data engineering assistant that automates data profiling, schema design, relationship discovery, and quality assessment. Powered by local LLM (Ollama) with zero API costs and complete privacy.

![Demo Screenshot](docs/screenshot.png) <!-- Add a screenshot later -->

## ✨ Features

### 📊 **Data Profiling**
- Comprehensive statistical analysis
- Column-level profiling with semantic type inference
- Data quality scoring with visual gauges
- Missing value detection and analysis

### 🤖 **AI-Powered Analysis (100% Free)**
- **Smart Recommendations** - Intelligent architecture suggestions
- **Semantic Understanding** - AI explains what each column means
- **PII Detection** - Automatic compliance scanning
- **Natural Language Q&A** - Ask questions about your data
- **Data Dictionary Generation** - Business-friendly descriptions
- **Quality Issue Analysis** - Root cause analysis with remediation steps

### 🏗️ **Schema Design**
- Automatic SQL schema generation
- Primary key detection
- Index recommendations
- Constraint suggestions
- Export to PostgreSQL, MySQL, SQLite

### 🔗 **Relationship Discovery**
- Automatic FK detection between datasets
- Relationship type classification (1-to-1, 1-to-many, many-to-many)
- Confidence scoring
- Visual relationship network diagrams

### 📈 **Interactive Dashboard**
- Beautiful Streamlit web interface
- Real-time visualizations with Plotly
- Multi-file upload support
- Export capabilities

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/data-architect-ai.git
cd data-architect-ai

# Install dependencies
pip install -r requirements.txt

# Install Ollama (for AI features)
# Download from: https://ollama.ai/download

# Pull the AI model
ollama pull llama3.2
```

### Run the Dashboard

```bash
streamlit run streamlit_app.py
```

Open your browser at `http://localhost:8501`

### Quick Example

```python
from llm_agent import LLMDataEngineeringAgent

# Initialize agent
agent = LLMDataEngineeringAgent(model="llama3.2")

# Load and analyze data
agent.load_data('your_data.csv', 'dataset_name')
agent.profile_dataset('dataset_name')

# AI-powered features
recommendations = agent.generate_smart_recommendations('dataset_name')
pii_columns = agent.detect_pii_columns('dataset_name')
answer = agent.ask_about_data('dataset_name', 'What are the quality issues?')
```

## 📦 What's Included

```
data-architect-ai/
├── streamlit_app.py              # Main Streamlit dashboard
├── data_engineering_agent.py     # Core profiling engine
├── llm_agent.py                  # LLM-enhanced agent
├── generate_sample_data.py       # Sample data generator
├── example_usage.py              # Usage examples
├── llm_example.py                # LLM feature demo
├── quick_start.py                # Quick start script
├── requirements.txt              # Dependencies
├── config.json                   # Configuration
├── README.md                     # Documentation
├── OLLAMA_SETUP.md              # Ollama setup guide
├── STREAMLIT_GUIDE.md           # Streamlit guide
└── sample_data/                 # Sample datasets
```

## 🎯 Use Cases

- **Data Migration** - Profile source data before ETL
- **Data Warehouse Design** - Design optimal schemas
- **Data Quality Assessment** - Identify and fix issues
- **Compliance** - Detect PII for GDPR/CCPA
- **Documentation** - Auto-generate data dictionaries
- **Database Modernization** - Analyze legacy data

## 🔥 Key Highlights

| Feature | Traditional Tools | Data Architect AI |
|---------|------------------|-------------------|
| **Cost** | $50-500/month | **FREE** |
| **Privacy** | Data sent to cloud | **100% Local** |
| **AI Analysis** | Limited/Manual | **Automated** |
| **Setup Time** | Hours | **< 5 minutes** |
| **Customization** | Limited | **Full Control** |

## 💡 AI Capabilities

### Powered by Local Ollama LLM

✅ **Zero API Costs** - Completely free forever  
✅ **Private** - Data never leaves your machine  
✅ **Offline** - Works without internet  
✅ **No Rate Limits** - Unlimited usage  
✅ **Fast** - No network latency  

### Supported Models

- **llama3.2** (2GB) - Recommended, fast
- **mistral** (4GB) - Best quality
- **phi** (1.6GB) - Lightweight
- **llama2** (3.8GB) - Stable

## 📊 Supported Data Formats

- CSV (`.csv`)
- Excel (`.xlsx`, `.xls`)
- JSON (`.json`)
- Parquet (`.parquet`)

## 🛠️ Technology Stack

- **Python 3.8+**
- **Streamlit** - Web dashboard
- **Pandas** - Data processing
- **Plotly** - Visualizations
- **Ollama** - Local LLM
- **NumPy** - Numerical computing

## 📖 Documentation

- [Ollama Setup Guide](OLLAMA_SETUP.md)
- [Streamlit Dashboard Guide](STREAMLIT_GUIDE.md)
- [Usage Examples](example_usage.py)
- [LLM Examples](llm_example.py)

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai) for making local LLMs accessible
- [Streamlit](https://streamlit.io) for the amazing framework
- The open-source community

## 📧 Contact

Your Name - [@yourtwitter](https://twitter.com/yourtwitter)

Project Link: [https://github.com/YOUR_USERNAME/data-architect-ai](https://github.com/YOUR_USERNAME/data-architect-ai)

---

⭐ **Star this repo if you find it useful!** ⭐

Built with ❤️ by Data Engineers, for Data Engineers
