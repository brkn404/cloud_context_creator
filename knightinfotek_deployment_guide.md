# 🚀 KnightInfotek Enhanced Context Builder - Deployment Guide

**Complete guide for deploying and hosting the enhanced context builder on your website**

## 🌐 Website Hosting Options

### 1. **GitHub Pages (Free)**
- **Best for**: Documentation, demos, code examples
- **Limitations**: No server-side execution, Python code runs locally
- **Setup**: Upload files to GitHub repository, enable Pages

### 2. **Heroku (Paid)**
- **Best for**: Full web application with API endpoints
- **Features**: Python runtime, environment variables, easy scaling
- **Cost**: Starting at $7/month

### 3. **PythonAnywhere (Paid)**
- **Best for**: Python web apps, educational purposes
- **Features**: Python 3.8+, web hosting, database support
- **Cost**: Starting at $5/month

### 4. **AWS/GCP/Azure (Enterprise)**
- **Best for**: Production deployments, high availability
- **Features**: Full control, auto-scaling, enterprise features
- **Cost**: Pay-as-you-use, typically $20-100+/month

## 📁 Files to Upload

### **Core Files**
```
knightinfotek-enhanced-context-builder/
├── knightinfotek_enhanced_context_builder.py  # Main tool
├── knightinfotek_requirements.txt             # Dependencies
├── knightinfotek_README.md                   # Documentation
├── knightinfotek_example_usage.py            # Usage examples
├── knightinfotek_deployment_guide.md         # This guide
└── .env.example                              # Environment template
```

### **Optional Files**
```
├── examples/                                 # Additional examples
│   ├── basic_usage.py
│   ├── llm_integration.py
│   └── batch_processing.py
├── tests/                                    # Test suite
├── docs/                                     # Extended documentation
└── web_interface/                            # Web UI (if building one)
```

## 🌐 GitHub Pages Deployment

### **Step 1: Create Repository**
```bash
# Create new repository on GitHub
# Name: knightinfotek-enhanced-context-builder
# Description: Professional-grade context building with technical depth
# Public repository
```

### **Step 2: Upload Files**
```bash
# Clone repository
git clone https://github.com/yourusername/knightinfotek-enhanced-context-builder.git
cd knightinfotek-enhanced-context-builder

# Copy all KnightInfotek files
cp knightinfotek_*.py ./
cp knightinfotek_*.md ./
cp knightinfotek_*.txt ./

# Commit and push
git add .
git commit -m "Initial commit: KnightInfotek Enhanced Context Builder"
git push origin main
```

### **Step 3: Enable GitHub Pages**
1. Go to repository **Settings** → **Pages**
2. **Source**: Deploy from a branch
3. **Branch**: main
4. **Folder**: / (root)
5. **Save**

### **Step 4: Custom Domain (Optional)**
1. **Custom domain**: `tools.knightinfotek.com`
2. **Enforce HTTPS**: ✅
3. **Save**

## 🚀 Heroku Deployment

### **Step 1: Create Web Application**
```bash
# Install Heroku CLI
brew install heroku/brew/heroku  # macOS
# or download from https://devcenter.heroku.com/articles/heroku-cli

# Login to Heroku
heroku login

# Create app
heroku create knightinfotek-context-builder
```

### **Step 2: Create Web Interface**
Create `app.py` for Flask web interface:

```python
from flask import Flask, render_template, request, jsonify
from knightinfotek_enhanced_context_builder import KnightInfotekEnhancedContextBuilder
import os

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/research', methods=['POST'])
def research_topic():
    try:
        data = request.get_json()
        topic = data.get('topic', '')
        
        if not topic:
            return jsonify({'error': 'Topic is required'}), 400
        
        # Initialize builder
        builder = KnightInfotekEnhancedContextBuilder()
        
        # Research topic
        research = builder.research_topic(topic)
        
        # Return results
        return jsonify({
            'success': True,
            'topic': research.topic,
            'topic_type': research.topic_type,
            'context': research.context,
            'enhanced_prompt': research.enhanced_prompt,
            'technical_depth': research.technical_depth
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
```

### **Step 3: Create Requirements**
```txt
Flask==2.3.3
python-dotenv==1.0.0
requests==2.31.0
gunicorn==21.2.0
```

### **Step 4: Create Procfile**
```
web: gunicorn app:app
```

### **Step 5: Deploy**
```bash
# Add files
git add app.py requirements.txt Procfile
git commit -m "Add web interface"
git push origin main

# Deploy to Heroku
git push heroku main

# Open app
heroku open
```

## 🌐 PythonAnywhere Deployment

### **Step 1: Create Account**
1. Visit [www.pythonanywhere.com](https://www.pythonanywhere.com)
2. Create account (free or paid)
3. Access **Web** tab

### **Step 2: Upload Files**
1. **Files** tab → Upload all KnightInfotek files
2. **Web** tab → **Add a new web app**
3. **Manual configuration**
4. **Python version**: 3.8+

### **Step 3: Configure Web App**
```python
# WSGI configuration file
import sys
path = '/home/yourusername/knightinfotek-enhanced-context-builder'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

### **Step 4: Set Environment Variables**
1. **Web** tab → **Environment variables**
2. Add:
   - `ABACUS_API_KEY`: your_key_here
   - `ABACUS_BASE_URL`: https://api.abacus.ai

## 🔧 Environment Configuration

### **Create .env.example**
```env
# Abacus.AI Configuration (Optional)
ABACUS_API_KEY=your_abacus_api_key_here
ABACUS_BASE_URL=https://api.abacus.ai

# Web Server Configuration
FLASK_ENV=production
FLASK_DEBUG=false
SECRET_KEY=your_secret_key_here

# Database Configuration (if using)
DATABASE_URL=sqlite:///knightinfotek.db
```

### **Production Environment Variables**
```bash
# Heroku
heroku config:set ABACUS_API_KEY=your_key_here
heroku config:set ABACUS_BASE_URL=https://api.abacus.ai

# PythonAnywhere
# Set in Web tab → Environment variables

# AWS/GCP/Azure
# Set in respective environment variable management
```

## 🌐 Web Interface Templates

### **Basic HTML Template**
Create `templates/index.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>KnightInfotek Enhanced Context Builder</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.1.3/dist/css/bootstrap.min.css" rel="stylesheet">
    <style>
        .result-section { margin-top: 20px; }
        .code-block { background: #f8f9fa; padding: 15px; border-radius: 5px; }
    </style>
</head>
<body>
    <div class="container mt-5">
        <h1 class="text-center mb-4">🚀 KnightInfotek Enhanced Context Builder</h1>
        <p class="text-center text-muted">Professional-grade context building with technical depth</p>
        
        <div class="row justify-content-center">
            <div class="col-md-8">
                <div class="card">
                    <div class="card-body">
                        <h5 class="card-title">Research Topic</h5>
                        <div class="mb-3">
                            <input type="text" class="form-control" id="topicInput" 
                                   placeholder="Enter a topic to research (e.g., 'AI-powered prompt injection attacks 2024')">
                        </div>
                        <button class="btn btn-primary" onclick="researchTopic()">Research Topic</button>
                    </div>
                </div>
                
                <div id="results" class="result-section" style="display: none;">
                    <div class="card">
                        <div class="card-header">
                            <h5>Research Results</h5>
                        </div>
                        <div class="card-body">
                            <div id="researchResults"></div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <script>
        async function researchTopic() {
            const topic = document.getElementById('topicInput').value;
            if (!topic) {
                alert('Please enter a topic');
                return;
            }
            
            try {
                const response = await fetch('/api/research', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({ topic: topic })
                });
                
                const data = await response.json();
                
                if (data.success) {
                    displayResults(data);
                } else {
                    alert('Error: ' + data.error);
                }
            } catch (error) {
                alert('Error: ' + error.message);
            }
        }
        
        function displayResults(data) {
            const resultsDiv = document.getElementById('results');
            const researchDiv = document.getElementById('researchResults');
            
            researchDiv.innerHTML = `
                <h6>Topic: ${data.topic}</h6>
                <p><strong>Type:</strong> ${data.topic_type}</p>
                <p><strong>Technical Depth:</strong> ${data.technical_depth ? 'High' : 'Standard'}</p>
                
                <h6 class="mt-3">Enhanced Context:</h6>
                <div class="code-block">
                    <pre>${data.context}</pre>
                </div>
                
                <h6 class="mt-3">Enhanced Prompt:</h6>
                <div class="code-block">
                    <pre>${data.enhanced_prompt}</pre>
                </div>
            `;
            
            resultsDiv.style.display = 'block';
        }
    </script>
</body>
</html>
```

## 📊 Performance Optimization

### **Caching Strategy**
```python
from flask_caching import Cache

cache = Cache(config={'CACHE_TYPE': 'simple'})

@app.route('/api/research', methods=['POST'])
@cache.memoize(timeout=3600)  # Cache for 1 hour
def research_topic():
    # ... existing code
```

### **Rate Limiting**
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/research', methods=['POST'])
@limiter.limit("10 per minute")
def research_topic():
    # ... existing code
```

## 🔒 Security Considerations

### **Input Validation**
```python
import re

def validate_topic(topic):
    # Allow alphanumeric, spaces, and common punctuation
    if not re.match(r'^[a-zA-Z0-9\s\-_.,!?()]+$', topic):
        return False
    if len(topic) > 500:  # Limit length
        return False
    return True

@app.route('/api/research', methods=['POST'])
def research_topic():
    topic = data.get('topic', '').strip()
    if not validate_topic(topic):
        return jsonify({'error': 'Invalid topic format'}), 400
```

### **API Key Protection**
```python
import os
from functools import wraps

def require_api_key(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if api_key != os.environ.get('REQUIRED_API_KEY'):
            return jsonify({'error': 'Invalid API key'}), 401
        return f(*args, **kwargs)
    return decorated_function

@app.route('/api/research', methods=['POST'])
@require_api_key
def research_topic():
    # ... existing code
```

## 📈 Monitoring & Analytics

### **Basic Logging**
```python
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@app.route('/api/research', methods=['POST'])
def research_topic():
    start_time = datetime.now()
    
    try:
        # ... existing code
        
        # Log success
        duration = (datetime.now() - start_time).total_seconds()
        logger.info(f"Research completed: {topic} in {duration:.2f}s")
        
    except Exception as e:
        # Log error
        logger.error(f"Research failed: {topic} - {str(e)}")
        raise
```

### **Health Check Endpoint**
```python
@app.route('/health')
def health_check():
    return jsonify({
        'status': 'healthy',
        'timestamp': datetime.now().isoformat(),
        'version': '1.0.0'
    })
```

## 🚀 Deployment Checklist

### **Pre-Deployment**
- [ ] All files uploaded and committed
- [ ] Environment variables configured
- [ ] Dependencies installed
- [ ] Tests passing locally
- [ ] Documentation updated

### **Deployment**
- [ ] Web interface created (if applicable)
- [ ] Server configured and running
- [ ] Domain configured (if custom)
- [ ] SSL certificate installed
- [ ] Environment variables set

### **Post-Deployment**
- [ ] Application accessible via URL
- [ ] API endpoints responding correctly
- [ ] Error handling working
- [ ] Logging configured
- [ ] Monitoring set up

## 🌐 Final URLs

### **GitHub Pages**
- **Repository**: `https://github.com/yourusername/knightinfotek-enhanced-context-builder`
- **Website**: `https://yourusername.github.io/knightinfotek-enhanced-context-builder/`
- **Custom Domain**: `https://tools.knightinfotek.com`

### **Heroku**
- **App URL**: `https://knightinfotek-context-builder.herokuapp.com`
- **API Endpoint**: `https://knightinfotek-context-builder.herokuapp.com/api/research`

### **PythonAnywhere**
- **Web App**: `https://yourusername.pythonanywhere.com`
- **API Endpoint**: `https://yourusername.pythonanywhere.com/api/research`

## 📞 Support & Maintenance

### **Regular Tasks**
- Monitor application performance
- Update dependencies monthly
- Review and rotate API keys
- Backup research data
- Monitor error logs

### **Contact Information**
- **Website**: [https://knightinfotek.com](https://knightinfotek.com)
- **Documentation**: [https://docs.knightinfotek.com](https://docs.knightinfotek.com)
- **Issues**: GitHub repository issues

---

**Your KnightInfotek Enhanced Context Builder is now ready for professional deployment! 🎉**
