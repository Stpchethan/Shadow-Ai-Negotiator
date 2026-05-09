# Shadow AI Negotiator

An autonomous AI-powered subscription negotiation assistant that analyzes, optimizes, and negotiates subscription renewal terms.

## Features

- **Subscription Analysis**: Analyzes subscription data and usage patterns
- **Price Optimization**: Identifies cost-saving opportunities
- **Negotiation**: Automated negotiation with service providers
- **Alerts**: Monitors renewal dates and sends alerts
- **Reporting**: Generates savings reports and recommendations

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```
3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - Unix/MacOS: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

## Usage

```bash
python app.py
```

## Project Structure

- `agents/`: AI agents for different negotiation tasks
- `prompts/`: System and negotiation prompts
- `tools/`: External tools (Tavily search, pricing scraper)
- `utils/`: Utility functions
- `data/`: Sample subscription data
- `assets/`: Project assets

## License

MIT
