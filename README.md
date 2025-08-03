# Classical Book Monetization WebApp

A Flask-based web application that converts public-domain classical literature into monetizable audiobooks and premium PDFs with integrated payment functionality.

## Features

- **Text-to-Speech Conversion**: Generate audiobook samples using OpenTTS
- **Multi-Voice Support**: Choose from different narration voices
- **Content Preview**: Listen to audio samples before purchase
- **Secure Payments**: Integrated payment processing (Stripe-ready)
- **Responsive UI**: Clean, user-friendly interface with Bootstrap/Jinja2

## Setup

1. Clone repository:
   ```bash
   git clone https://github.com/yourusername/classical-books-webapp.git
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

4. Run development server:
   ```bash
   flask run
   ```

## Project Structure

```
.
├── app.py                # Main application logic
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── static/               # Static files
│   ├── audio/            # Generated audio samples
│   ├── css/              # Stylesheets
│   └── images/           # Book cover art
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Homepage
│   └── book.html         # Book detail page
└── README.md             # This documentation
```
## Support

For issues or feature requests, please open an issue on GitHub.
