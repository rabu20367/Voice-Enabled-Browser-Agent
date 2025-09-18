# Voice-Enabled Browser Agent

A revolutionary voice-controlled browser automation system powered by Deepgram's real-time streaming API, Browserbase, and intelligent LLM orchestration. Experience sub-200ms latency voice commands with continuous conversation flow.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com/)

## 🚀 Key Innovations

- **Real-Time Streaming**: Continuous voice interaction with Deepgram's live streaming API
- **Sub-200ms Latency**: Optimized for instant response and natural conversation
- **Intelligent Context**: LLM-powered intent parsing with conversation memory
- **Smart Automation**: Browserbase integration with self-healing selectors
- **Performance Monitoring**: Real-time metrics with TTFAA (Time to First Accurate Action) tracking

## 🏗️ Architecture

```mermaid
flowchart TD
    A[Voice Input] --> B[Deepgram Streaming]
    B --> C[Intent Parser with LLM]
    C --> D[Browser Automation]
    D --> E[Real-Time Feedback]
    E --> F[Performance Monitoring]
    
    G[Context Manager] --> C
    G --> D
    H[Safety Guardrails] --> D
    I[Session Persistence] --> G
```

## 🛠️ Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Voice-Enabled-Browser-Agent
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   ```bash
   cp config.env.example .env
   # Edit .env with your API keys
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

5. **Open your browser**
   Navigate to `http://localhost:8000`

## 🔧 Configuration

### Required API Keys

- **Deepgram API Key**: Get from [Deepgram Console](https://console.deepgram.com/)
- **Browserbase API Key**: Get from [Browserbase Dashboard](https://browserbase.com/)
- **OpenAI API Key**: Get from [OpenAI Platform](https://platform.openai.com/)

### Environment Variables

```env
DEEPGRAM_API_KEY=your_deepgram_api_key
BROWSERBASE_API_KEY=your_browserbase_api_key
OPENAI_API_KEY=your_openai_api_key
DEBUG=false
LOG_LEVEL=info
HOST=0.0.0.0
PORT=8000
```

## 🎯 Usage

### Voice Commands

The system supports natural language commands:

- **Navigation**: "Go to google.com", "Navigate to Amazon"
- **Search**: "Search for red shoes under 50 dollars"
- **Interaction**: "Click the search button", "Type hello world"
- **Data Extraction**: "Extract all product names", "Get the prices"
- **E-commerce**: "Add the first item to cart", "Proceed to checkout"

### Real-Time Features

- **Live Transcript**: See your speech in real-time
- **Confidence Scoring**: Visual confidence indicators
- **Screenshot Capture**: Live browser view updates
- **Performance Metrics**: TTFAA, accuracy, and error rates
- **Activity Logging**: Complete command history

## 📊 Performance Metrics

The system tracks key performance indicators:

- **TTFAA**: Time to First Accurate Action (target: <2.5s)
- **Transcription Latency**: Real-time speech processing speed
- **Confidence Scores**: Intent parsing accuracy
- **Error Rates**: System reliability metrics
- **Performance Grade**: Overall system performance (A-D)

## 🏛️ Project Structure

```
Voice-Enabled-Browser-Agent/
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
├── config.env.example     # Environment configuration template
├── README.md              # This file
├── src/
│   ├── __init__.py
│   ├── config.py          # Configuration management
│   ├── voice_processor.py # Deepgram streaming integration
│   ├── intent_parser.py   # LLM-powered intent parsing
│   ├── browser_automation.py # Browserbase automation
│   ├── context_manager.py # Conversation context management
│   └── performance_monitor.py # Real-time metrics
├── sessions/              # Session data storage
├── screenshots/           # Browser screenshots
└── logs/                  # Application logs
```

## 🔒 Safety Features

- **Confirmation Prompts**: High-risk actions require explicit confirmation
- **Error Recovery**: Automatic retry with intelligent fallback
- **Session Isolation**: Each conversation is isolated and secure
- **Input Validation**: All commands are validated before execution

## 🚀 Advanced Features

### Continuous Streaming
- Real-time audio processing with Deepgram
- No need to press buttons between commands
- Natural conversation flow

### Intelligent Context
- Remembers previous actions and context
- Learns from user preferences
- Maintains conversation state

### Smart Automation
- Self-healing selectors
- Intelligent element detection
- Adaptive error recovery

### Performance Optimization
- Sub-200ms latency target
- Efficient resource usage
- Real-time performance monitoring

## 🛡️ Security

- All API keys are stored securely in environment variables
- Session data is encrypted and stored locally
- No sensitive data is logged or transmitted
- Secure WebSocket connections

## 📈 Monitoring

The system provides comprehensive monitoring:

- Real-time performance dashboards
- Detailed activity logs
- Error tracking and reporting
- Session analytics

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

- Check the logs in the `logs/` directory
- Review the performance metrics at `/performance`
- Open an issue on GitHub

## 🔮 Future Enhancements

- Multi-language support
- Custom voice training
- Advanced analytics dashboard
- Mobile app integration
- Team collaboration features

---

## 👨‍💻 Author

**Hasibur Rashid**  
Email: atm.hasibur.rashid20367@gmail.com

**Built with ❤️ using Deepgram, Browserbase, and OpenAI**
