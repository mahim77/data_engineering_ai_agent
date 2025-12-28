# Setting Up Ollama (Free Local LLM)

## What is Ollama?
Ollama allows you to run large language models locally on your machine - **completely free, no API costs!**

## Installation Steps

### 1. Download Ollama

**Windows:**
```powershell
# Download from: https://ollama.ai/download
# Or use winget:
winget install Ollama.Ollama
```

### 2. Install a Model

After installing Ollama, open PowerShell and run:

```powershell
# Recommended: Fast and capable (2GB)
ollama pull llama3.2

# Alternative options:
# ollama pull mistral      # 4GB - Very good quality
# ollama pull phi          # 1.6GB - Lightweight
# ollama pull llama2       # 3.8GB - Older but reliable
```

### 3. Verify Installation

```powershell
# Check if Ollama is running
ollama list

# Test it
ollama run llama3.2
# Type "Hello" and press Enter
# Type /bye to exit
```

### 4. Use with the Data Engineering Agent

```python
from llm_agent import LLMDataEngineeringAgent

# Initialize with Ollama
agent = LLMDataEngineeringAgent(output_dir="output", model="llama3.2")

# Load your data
agent.load_data('sample_data/customers.csv', 'customers')
agent.profile_dataset('customers')

# Use LLM features!
recommendations = agent.generate_smart_recommendations('customers')
print(recommendations)

# Ask questions
answer = agent.ask_about_data('customers', 'Which columns have quality issues?')
print(answer)

# Detect PII
pii_columns = agent.detect_pii_columns('customers')
print(f"PII columns: {pii_columns}")
```

## Available Models

| Model | Size | Speed | Quality | Best For |
|-------|------|-------|---------|----------|
| **llama3.2** | 2GB | Fast | Good | Recommended for most users |
| phi | 1.6GB | Very Fast | Fair | Low-resource machines |
| mistral | 4GB | Medium | Excellent | Best quality |
| llama2 | 3.8GB | Medium | Good | Stable choice |

## LLM-Enhanced Features

### 1. Semantic Column Analysis
```python
insights = agent.analyze_column_semantics('customers', 'email')
print(insights['llm_insights'])
```

### 2. Smart Recommendations
```python
recommendations = agent.generate_smart_recommendations('customers')
print(recommendations)
```

### 3. Relationship Explanations
```python
relationships = agent.discover_relationships()
for rel in relationships:
    explanation = agent.explain_relationship(rel)
    print(explanation)
```

### 4. Data Dictionary Generation
```python
data_dict = agent.generate_data_dictionary('customers')
for col, desc in data_dict.items():
    print(f"{col}: {desc}")
```

### 5. Natural Language Questions
```python
answer = agent.ask_about_data('customers', 'What are the main data quality issues?')
print(answer)
```

### 6. PII Detection
```python
pii_cols = agent.detect_pii_columns('customers')
print(f"Columns with PII: {pii_cols}")
```

### 7. Quality Issue Explanations
```python
explanation = agent.explain_quality_issues('customers')
print(explanation)
```

## Troubleshooting

### Ollama not found
```powershell
# Make sure Ollama is running
ollama serve
```

### Model not found
```powershell
# List available models
ollama list

# Pull the model
ollama pull llama3.2
```

### Slow performance
- Use a smaller model (phi or llama3.2)
- Close other applications
- Reduce the number of columns analyzed at once

### Connection errors
```powershell
# Check if Ollama is running
curl http://localhost:11434/api/tags
```

## System Requirements

**Minimum:**
- 8GB RAM
- 5GB free disk space

**Recommended:**
- 16GB RAM
- 10GB free disk space
- GPU (optional, speeds up processing)

## Benefits vs Cloud LLMs

✅ **Free** - No API costs ever  
✅ **Private** - Data never leaves your machine  
✅ **Offline** - Works without internet  
✅ **No Rate Limits** - Use as much as you want  
✅ **Fast** - No network latency  

❌ **Requires local resources** - Uses RAM/CPU  
❌ **Initial setup** - Need to download models  
❌ **Slightly lower quality** - than GPT-4 (but very good!)

## Tips for Best Results

1. **Start small** - Use llama3.2 (2GB) first
2. **Clear prompts** - The agent is designed with good prompts already
3. **Be patient** - First run may be slower (model loading)
4. **Monitor resources** - Check Task Manager if slow

## Advanced: GPU Acceleration

If you have an NVIDIA GPU:
```powershell
# Ollama automatically uses GPU if available
# Verify GPU is being used:
ollama run llama3.2 --verbose
```

## Questions?

- Ollama Docs: https://github.com/ollama/ollama
- Model Library: https://ollama.ai/library
- Discord: https://discord.gg/ollama
