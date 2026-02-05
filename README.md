# GM0RI - Advanced OSINT Framework
```
 ██████╗ ███╗   ███╗ ██████╗ ██████╗ ██╗
██╔════╝ ████╗ ████║██╔═████╗██╔══██╗██║
██║  ███╗██╔████╔██║██║██╔██║██████╔╝██║
██║   ██║██║╚██╔╝██║████╔╝██║██╔══██╗██║
╚██████╔╝██║ ╚═╝ ██║╚██████╔╝██║  ██║██║
 ╚═════╝ ╚═╝     ╚═╝ ╚═════╝ ╚═╝  ╚═╝╚═╝
```

**GM0RI** is a professional OSINT (Open Source Intelligence) framework designed for information gathering and reconnaissance. Built with Python, it features AI-powered analysis using Google Gemini.

## 🚀 Features

- **Module 1**: IP Address Collection from Domain
  - A, AAAA, MX, NS record enumeration
  - IPv4 and IPv6 support
  
- **Module 2**: WHOIS Domain Information
  - Registration details
  - Contact information
  - Name server data
  
- **Module 3**: Deep IP Address Collector
  - Subdomain enumeration
  - Geolocation mapping
  - ISP and organization detection
  
- **Module 4**: Full Scan (All Modules)
  - Comprehensive reconnaissance
  - Automated report generation
  
- **Module 5**: IP Geolocation & Physical Address Lookup
  - Precise coordinate mapping
  - Reverse geocoding
  - Google Maps integration
  - Physical address components
  
- **Module 6**: AI-Powered Analysis
  - Security assessment
  - Vulnerability detection
  - Infrastructure recommendations
  - Pattern analysis using Google Gemini

## 📋 Requirements

- Kali Linux (or any Linux distribution)
- Python 3.x
- Internet connection

## 🔧 Installation

### 1. Clone the repository
```bash
git clone https://github.com/YourUsername/GM0RI.git
cd GM0RI
```

### 2. Install dependencies
```bash
pip3 install -r requirements.txt
```

Or install manually:
```bash
pip3 install colorama requests dnspython python-whois google-generativeai geopy --break-system-packages
```

### 3. Configure API Key
Edit `gm0ri.py` and add your Google Gemini API key:
```python
self.api_key = "YOUR_API_KEY_HERE"
```

Get your free API key from: https://makersuite.google.com/app/apikey

### 4. Make executable
```bash
chmod +x gm0ri.py
```

## 💻 Usage

Run the tool:
```bash
python3 gm0ri.py
```

### Quick Examples

**IP Collection:**
```
GM0RI > 1
Enter domain: example.com
```

**Full Reconnaissance:**
```
GM0RI > 4
Enter domain: target.com
```

**Geolocation Lookup:**
```
GM0RI > 5
Enter IP address: 8.8.8.8
```

## 📸 Screenshots

[Add screenshots here if you want]

## ⚠️ Legal Disclaimer

**FOR EDUCATIONAL PURPOSES ONLY**

This tool is created for educational purposes and legitimate security research. Users are responsible for complying with all applicable laws and regulations. Unauthorized access to computer systems is illegal.

- Always get proper authorization before scanning
- Respect robots.txt and terms of service
- Don't use for malicious purposes
- Follow responsible disclosure practices

## 🛡️ Ethical Usage

GM0RI should only be used:
- On systems you own
- On systems you have explicit permission to test
- For educational and research purposes
- For legitimate security assessments

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**GM0RI Framework**
- GitHub: [@nikegordon](https://github.com/nikegordonhop-creator)

## 🙏 Acknowledgments

- Google Gemini AI for intelligent analysis
- The OSINT community
- All contributors

## 📊 Version History

- v2.0 - AI Integration, Geolocation Module
- v1.0 - Initial Release

---

**⚡ Built with Python | Powered by AI**
