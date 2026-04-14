MODEL_CARD_TEMPLATE = """
<div class="model-card-container">
    <div class="model-card-header">
        <span class="model-badge">{{ model_type }} | v{{ version }}</span>
        <h1 class="model-card-title">{{ name }}</h1>
        <p style="color: #a0a0a0; margin-top: 10px;">{{ description }}</p>
    </div>

    <div class="section-title">🚀 Performance Metrics</div>
    <div class="metric-grid">
        <div class="metric-card">
            <div class="metric-value">{{ accuracy }}%</div>
            <div class="metric-label">Accuracy</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{{ latency }}ms</div>
            <div class="metric-label">Latency</div>
        </div>
        <div class="metric-card">
            <div class="metric-value">{{ f1_score }}</div>
            <div class="metric-label">F1 Score</div>
        </div>
    </div>

    <div class="section-title">📊 Dataset Details</div>
    <p><strong>Training Data:</strong> {{ training_data }}</p>
    <p><strong>Dataset Size:</strong> {{ dataset_size }} samples</p>
    <p><strong>License:</strong> <span style="color: #00f2ff;">{{ license }}</span></p>

    <div class="section-title">⚠️ Limitations & Biases</div>
    <div class="limitation-box">
        {{ limitations }}
    </div>

    <div class="section-title">🛠️ Usage</div>
    <div style="background: #000; padding: 15px; border-radius: 8px; font-family: monospace; color: #0f0; margin-top: 10px;">
        pip install antigravity-models<br>
        import model_sdk<br>
        model = model_sdk.load("{{ name }}")
    </div>
</div>
"""

MARKDOWN_TEMPLATE = """# Model Card: {{ name }}

## Model Details
- **Version:** {{ version }}
- **Type:** {{ model_type }}
- **License:** {{ license }}

## Description
{{ description }}

## Performance Metrics
| Metric | Value |
| --- | --- |
| Accuracy | {{ accuracy }}% |
| Latency | {{ latency }}ms |
| F1 Score | {{ f1_score }} |

## Dataset Details
- **Training Data:** {{ training_data }}
- **Dataset Size:** {{ dataset_size }}

## Limitations
{{ limitations }}

## Usage
```python
pip install antigravity-models
import model_sdk
model = model_sdk.load("{{ name }}")
```
"""
