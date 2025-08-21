# Orbix: Advanced Automation Hub
# -----------------------------------------
# A futuristic Streamlit multi-page application featuring:
# - Python Automation Engine
# - Web Development Tools
# - Linux System Management
# - Docker Container Operations
# - Windows Automation Suite
# - AI-Powered File Management
# - Machine Learning Workbench
# - Cloud Infrastructure Tools

import streamlit as st
import tempfile
import os
import subprocess
import webbrowser
import time
import requests
from functools import wraps
from datetime import datetime

# Optional imports with error handling
try:
    import boto3
    BOTO3_AVAILABLE = True
except ImportError:
    BOTO3_AVAILABLE = False
    st.warning("⚠️ boto3 not available. AWS features will be disabled.")

try:
    from streamlit_option_menu import option_menu
    OPTION_MENU_AVAILABLE = True
except ImportError:
    OPTION_MENU_AVAILABLE = False
    st.error("❌ streamlit-option-menu not available. Please install it.")

try:
    import paramiko
    PARAMIKO_AVAILABLE = True
except ImportError:
    PARAMIKO_AVAILABLE = False
    st.warning("⚠️ paramiko not available. SSH features will be disabled.")

try:
    import pywhatkit as py
    PYWHATKIT_AVAILABLE = True
except ImportError:
    PYWHATKIT_AVAILABLE = False
    st.warning("⚠️ pywhatkit not available. WhatsApp features will be disabled.")

try:
    from instagrapi import Client
    INSTAGRAPI_AVAILABLE = True
except ImportError:
    INSTAGRAPI_AVAILABLE = False
    st.warning("⚠️ instagrapi not available. Instagram features will be disabled.")

try:
    from twilio.rest import Client as TwilioClient
    TWILIO_AVAILABLE = True
except ImportError:
    TWILIO_AVAILABLE = False
    st.warning("⚠️ twilio not available. Phone call features will be disabled.")

try:
    import pyttsx3
    PYTTSX3_AVAILABLE = True
except ImportError:
    PYTTSX3_AVAILABLE = False
    st.warning("⚠️ pyttsx3 not available. Text-to-speech features will be disabled.")

try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except ImportError:
    SPEECH_RECOGNITION_AVAILABLE = False
    st.warning("⚠️ speech_recognition not available. Speech-to-text features will be disabled.")

try:
    import google.generativeai as genai
    GEMINI_AVAILABLE = True
except ImportError:
    GEMINI_AVAILABLE = False
    st.warning("⚠️ google-generativeai not available. AI features will be disabled.")

try:
    from bs4 import BeautifulSoup
    BEAUTIFULSOUP_AVAILABLE = True
except ImportError:
    BEAUTIFULSOUP_AVAILABLE = False
    st.warning("⚠️ beautifulsoup4 not available. Web scraping features will be disabled.")

# Page configuration - MUST be first Streamlit command
st.set_page_config(
    page_title="Orbix",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Configure Gemini AI - Use environment variable for API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
if GEMINI_AVAILABLE and GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel("models/gemini-1.5-flash")
else:
    model = None
    st.warning("⚠️ GEMINI_API_KEY environment variable not set. AI features will be disabled.")

# Custom CSS for Orbix theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;400;500;600;700&display=swap');
    
    .main {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
        color: #00ffff;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0a0a0a 0%, #1a1a2e 50%, #16213e 100%);
    }
    
    .sidebar .sidebar-content {
        background: linear-gradient(180deg, #0f0f23 0%, #1a1a2e 100%);
        border-right: 2px solid #00ffff;
    }
    
    .cyber-title {
        font-family: 'Orbitron', monospace;
        font-size: 3.5rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00ffff, #ff00ff, #ffff00);
        background-size: 200% 200%;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: cyberGlow 3s ease-in-out infinite;
        text-align: center;
        margin: 2rem 0;
        text-shadow: 0 0 30px rgba(0, 255, 255, 0.5);
    }
    
    @keyframes cyberGlow {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }
    
    .cyber-card {
        background: rgba(15, 15, 35, 0.9);
        border: 2px solid #00ffff;
        border-radius: 15px;
        padding: 2rem;
        margin: 1rem 0;
        box-shadow: 0 0 20px rgba(0, 255, 255, 0.3);
        transition: all 0.3s ease;
        backdrop-filter: blur(10px);
    }
    
    .cyber-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 0 30px rgba(0, 255, 255, 0.6);
        border-color: #ff00ff;
    }
    
    .cyber-button {
        background: linear-gradient(45deg, #00ffff, #0080ff);
        color: #000;
        border: none;
        padding: 12px 24px;
        border-radius: 25px;
        font-family: 'Rajdhani', sans-serif;
        font-weight: 600;
        font-size: 1rem;
        cursor: pointer;
        transition: all 0.3s ease;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    .cyber-button:hover {
        background: linear-gradient(45deg, #ff00ff, #8000ff);
        transform: scale(1.05);
        box-shadow: 0 0 20px rgba(255, 0, 255, 0.5);
    }
    
    .cyber-header {
        font-family: 'Orbitron', monospace;
        color: #00ffff;
        text-shadow: 0 0 10px rgba(0, 255, 255, 0.5);
        border-bottom: 2px solid #00ffff;
        padding-bottom: 10px;
        margin-bottom: 20px;
    }
    
    .cyber-subheader {
        font-family: 'Rajdhani', sans-serif;
        color: #ff00ff;
        font-weight: 600;
        margin: 15px 0;
    }
    
    .metric-item {
        background: rgba(15, 15, 35, 0.8);
        border: 1px solid #00ffff;
        border-radius: 10px;
        padding: 1.5rem;
        text-align: center;
        transition: all 0.3s ease;
        backdrop-filter: blur(5px);
    }
    
    .metric-item:hover {
        background: rgba(25, 25, 55, 0.9);
        border-color: #ff00ff;
        transform: translateY(-3px);
    }
    
    .metric-icon {
        font-size: 3rem;
        margin-bottom: 1rem;
    }
    
    .metric-title {
        font-family: 'Orbitron', monospace;
        color: #00ffff;
        font-size: 1.2rem;
        margin-bottom: 0.5rem;
    }
    
    .metric-desc {
        font-family: 'Rajdhani', sans-serif;
        color: #cccccc;
        font-size: 0.9rem;
    }
    
    .success-message {
        background: rgba(0, 255, 0, 0.1);
        border: 1px solid #00ff00;
        border-radius: 8px;
        padding: 15px;
        color: #00ff00;
        font-family: 'Rajdhani', sans-serif;
    }
    
    .error-message {
        background: rgba(255, 0, 0, 0.1);
        border: 1px solid #ff0000;
        border-radius: 8px;
        padding: 15px;
        color: #ff0000;
        font-family: 'Rajdhani', sans-serif;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar Navigation
with st.sidebar:
    st.markdown("""
        <div style="text-align: center; padding: 20px 0;">
            <div style="font-size: 4rem; margin-bottom: 10px;">🚀</div>
            <h2 style="font-family: 'Orbitron', monospace; color: #00ffff; margin: 0;">ORBIX</h2>
            <h3 style="font-family: 'Orbitron', monospace; color: #ff00ff; margin: 0;">HUB</h3>
            <div style="font-size: 0.8rem; color: #888; margin-top: 10px;">Advanced Automation Hub</div>
        </div>
    """, unsafe_allow_html=True)
    
    if OPTION_MENU_AVAILABLE:
        selected = option_menu(
            menu_title="Navigation Console",
            options=[
                "🏠 Command Center",
                "🐍 Python Automation Engine",
                "🌐 Web Development Arsenal",
                "🐧 Linux Command Center",
                "🐳 Docker Operations Hub",
                "🪟 Windows Automation Suite",
                "🗂️ AI-Powered File Nexus",
                "🤖 AI Assistant Hub",
                "🚀 Machine Learning Lab",
                "☁️ Cloud Infrastructure",
                "⚙️ Kubernetes Control",
                "🎯 Prompt Engineering Lab",
                "👁️ Computer Vision Zone",
                "⚡ JavaScript Development",
                "🔧 Jenkins Automation",
                "📚 Git Version Control",
                "🌐 Full Stack Development"
            ],
            icons=[
                "house-door",
                "code-slash",
                "globe",
                "terminal-fill",
                "box-seam",
                "windows",
                "folder2-open",
                "robot",
                "rocket-takeoff",
                "cloud",
                "diagram-3-fill",
                "lightbulb-fill",
                "eye",
                "lightning-charge",
                "gear",
                "book",
                "globe2"
            ],
            default_index=0,
            styles={
                "container": {"background": "rgba(15, 15, 35, 0.9)", "border": "2px solid #00ffff"},
                "nav-link": {"color": "#00ffff", "font-family": "'Rajdhani', sans-serif"},
                "nav-link-selected": {"background": "linear-gradient(45deg, #00ffff, #0080ff)", "color": "#000"}
            }
        )
    else:
        st.error("❌ streamlit-option-menu is not available. Please install it.")
        st.stop()

# Utility Functions
def speak(text):
    if PYTTSX3_AVAILABLE:
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
    else:
        st.warning("Text-to-speech is disabled as pyttsx3 is not available.")

logs = []
def log_task(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        logs.append(f"[{datetime.now()}] {func.__name__} executed")
        return func(*args, **kwargs)
    return wrapper

# Command Center (Home)
if selected == "🏠 Command Center":
    st.markdown('<h1 class="cyber-title">Orbix</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-family: \'Rajdhani\', sans-serif; font-size: 1.2rem; color: #cccccc;">Welcome to Orbix - the future of automation. Your command center for all things tech.</p>', unsafe_allow_html=True)
    
    # System Status
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-header">System Status</h3>', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f'''
            <div class="metric-item">
                <div class="metric-icon">🟢</div>
                <div class="metric-title">Core Systems</div>
                <div class="metric-desc">Online</div>
            </div>
        ''', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'''
            <div class="metric-item">
                <div class="metric-icon">🟢</div>
                <div class="metric-title">AI Engine</div>
                <div class="metric-desc">Active</div>
            </div>
        ''', unsafe_allow_html=True)
    
    with col3:
        st.markdown(f'''
            <div class="metric-item">
                <div class="metric-icon">🟢</div>
                <div class="metric-title">Network</div>
                <div class="metric-desc">Connected</div>
            </div>
        ''', unsafe_allow_html=True)
    
    with col4:
        st.markdown(f'''
            <div class="metric-item">
                <div class="metric-icon">🟢</div>
                <div class="metric-title">Security</div>
                <div class="metric-desc">Protected</div>
            </div>
        ''', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Available Modules
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-header">Available Modules</h3>', unsafe_allow_html=True)
    
    modules = [
        {"icon": "🐍", "title": "Python Automation Engine", "desc": "Advanced Python scripting and automation tools"},
        {"icon": "🌐", "title": "Web Development Arsenal", "desc": "HTML/JS development and testing tools"},
        {"icon": "🐧", "title": "Linux Command Center", "desc": "SSH-based Linux system management"},
        {"icon": "🐳", "title": "Docker Operations Hub", "desc": "Container management and orchestration"},
        {"icon": "🪟", "title": "Windows Automation Suite", "desc": "Windows OS automation tools"},
        {"icon": "🗂️", "title": "AI-Powered File Nexus", "desc": "Intelligent file management with AI"},
        {"icon": "🤖", "title": "AI Assistant Hub", "desc": "Gemini and GPT-powered automation"},
        {"icon": "🚀", "title": "Machine Learning Lab", "desc": "ML model training and deployment"},
        {"icon": "☁️", "title": "Cloud Infrastructure", "desc": "AWS and cloud automation tools"},
        {"icon": "⚙️", "title": "Kubernetes Control", "desc": "K8s cluster management"},
        {"icon": "🎯", "title": "Prompt Engineering Lab", "desc": "AI prompt optimization tools"},
        {"icon": "👁️", "title": "Computer Vision Zone", "desc": "OpenCV and image processing"}
    ]
    
    cols = st.columns(3)
    for i, module in enumerate(modules):
        with cols[i % 3]:
            st.markdown(f'''
                <div class="metric-item">
                    <div class="metric-icon">{module['icon']}</div>
                    <div class="metric-title">{module['title']}</div>
                    <div class="metric-desc">{module['desc']}</div>
                </div>
            ''', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Python Automation Engine
elif selected == "🐍 Python Automation Engine":
    st.markdown('<h2 class="cyber-header">🐍 Python Automation Engine</h2>', unsafe_allow_html=True)
    
    task = st.selectbox("Select Automation Task:", [
        "Send WhatsApp Message", "Send Email", "Post to Instagram",
        "Make a Call", "Ask Gemini AI", "Scrape Website", "Text to Speech", "Speech to Text",
        "Read RAM", "Send WhatsApp without Contact", "Send SMS", "Google Search", "Post to Social Media",
        "Download Website Data", "Anonymous Email", "Tuple vs List", "Create Digital Image", "Face Swap"
    ], key="python_task")
    
    if task == "Send WhatsApp Message":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📱 WhatsApp Automation</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            mob = st.text_input("Mobile Number:", placeholder="+1234567890")
            msg = st.text_area("Message:", placeholder="Enter your message here")
        
        with col2:
            hour = st.number_input("Hour (24h):", 0, 23, value=datetime.now().hour)
            minute = st.number_input("Minute:", 0, 59, value=(datetime.now().minute + 2) % 60)
        
        if st.button("🚀 Send WhatsApp", key="whatsapp_btn"):
            if mob and msg:
                try:
                    if PYWHATKIT_AVAILABLE:
                        py.sendwhatmsg(mob, msg, int(hour), int(minute))
                        st.markdown('<div class="success-message">✅ WhatsApp message scheduled successfully!</div>', unsafe_allow_html=True)
                    else:
                        st.warning("pywhatkit is not available. Cannot send WhatsApp message.")
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please fill in mobile number and message")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Send Email":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📧 Email Automation</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            sender_email = st.text_input("Your Email:", placeholder="your@email.com")
            password = st.text_input("Password:", type="password")
            smtp_server = st.selectbox("SMTP Server:", ["smtp.gmail.com", "smtp.outlook.com", "smtp.yahoo.com"])
        
        with col2:
            recipient_email = st.text_input("Recipient Email:", placeholder="recipient@email.com")
            subject = st.text_input("Subject:", placeholder="Email Subject")
            message = st.text_area("Message:", placeholder="Your message here")
        
        if st.button("🚀 Send Email", key="email_btn"):
            if sender_email and password and recipient_email and subject and message:
                try:
                    import smtplib
                    from email.mime.text import MIMEText
                    from email.mime.multipart import MIMEMultipart
                    
                    # Create message
                    msg = MIMEMultipart()
                    msg['From'] = sender_email
                    msg['To'] = recipient_email
                    msg['Subject'] = subject
                    msg.attach(MIMEText(message, 'plain'))
                    
                    # Send email
                    server = smtplib.SMTP(smtp_server, 587)
                    server.starttls()
                    server.login(sender_email, password)
                    text = msg.as_string()
                    server.sendmail(sender_email, recipient_email, text)
                    server.quit()
                    
                    st.markdown('<div class="success-message">✅ Email sent successfully!</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please fill in all fields")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Post to Instagram":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📸 Instagram Automation</h3>', unsafe_allow_html=True)
        
        username = st.text_input("Instagram Username:", placeholder="your_username")
        password = st.text_input("Instagram Password:", type="password")
        caption = st.text_area("Caption:", placeholder="Your post caption")
        image_file = st.file_uploader("Upload Image:", type=['jpg', 'jpeg', 'png'])
        
        if st.button("🚀 Post to Instagram", key="instagram_btn"):
            if username and password and caption and image_file:
                try:
                    # Save uploaded image temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix='.jpg') as tmp_file:
                        tmp_file.write(image_file.read())
                        tmp_path = tmp_file.name
                    
                    # Instagram posting logic (simplified)
                    st.info("Instagram posting requires proper authentication. This is a demo.")
                    st.markdown('<div class="success-message">✅ Image prepared for posting!</div>', unsafe_allow_html=True)
                    
                    # Clean up temp file
                    os.unlink(tmp_path)
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please fill in all fields and upload an image")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Make a Call":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📞 Call Automation</h3>', unsafe_allow_html=True)
        
        st.info("Phone calling requires Twilio account and credits")
        
        account_sid = st.text_input("Twilio Account SID:", placeholder="your_account_sid")
        auth_token = st.text_input("Twilio Auth Token:", type="password")
        from_number = st.text_input("From Number (Twilio):", placeholder="+1234567890")
        to_number = st.text_input("To Number:", placeholder="+1234567890")
        
        if st.button("🚀 Make Call", key="call_btn"):
            if TWILIO_AVAILABLE and account_sid and auth_token and from_number and to_number:
                try:
                    client = TwilioClient(account_sid, auth_token)
                    call = client.calls.create(
                        url='http://demo.twilio.com/docs/voice.xml',
                        to=to_number,
                        from_=from_number
                    )
                    st.markdown('<div class="success-message">✅ Call initiated successfully!</div>', unsafe_allow_html=True)
                    st.info(f"Call SID: {call.sid}")
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please fill in all Twilio credentials or Twilio is not available.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Ask Gemini AI":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🤖 Gemini AI Assistant</h3>', unsafe_allow_html=True)
        
        if not GEMINI_AVAILABLE:
            st.error("❌ Gemini AI is not available. Please set the GEMINI_API_KEY environment variable.")
        else:
            user_input = st.text_area("Ask Gemini:", placeholder="What would you like to know?")
            
            if st.button("🚀 Ask AI", key="gemini_btn"):
                if user_input:
                    try:
                        response = model.generate_content(user_input)
                        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                        st.markdown(f"**AI Response:**\n\n{response.text}")
                        st.markdown('</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
                else:
                    st.warning("Please enter a question")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Scrape Website":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔍 Web Scraping</h3>', unsafe_allow_html=True)
        
        url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")
        
        if st.button("🔍 Scrape Website", key="scrape_btn"):
            if url:
                if not BEAUTIFULSOUP_AVAILABLE:
                    st.error("❌ BeautifulSoup is not available. Please install beautifulsoup4.")
                else:
                    try:
                        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
                        response = requests.get(url, headers=headers, timeout=10)
                        response.raise_for_status()
                        
                        soup = BeautifulSoup(response.content, 'html.parser')
                        
                        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                        st.markdown("**Page Information:**")
                        st.write(f"**Title:** {soup.title.string if soup.title else 'No title found'}")
                        st.write(f"**Status Code:** {response.status_code}")
                        st.write(f"**Content Length:** {len(response.content)} characters")
                        
                        # Extract links
                        links = soup.find_all('a', href=True)
                        if links:
                            st.write(f"**Number of Links:** {len(links)}")
                            st.write("**Sample Links:**")
                            for link in links[:5]:
                                st.write(f"- {link.text.strip()}: {link['href']}")
                        
                        # Extract text content
                        text_content = soup.get_text()
                        st.write("**Content Preview:**")
                        st.text(text_content[:1000] + "..." if len(text_content) > 1000 else text_content)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                    except Exception as e:
                        st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter a URL")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Text to Speech":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔊 Text to Speech</h3>', unsafe_allow_html=True)
        
        text_input = st.text_area("Enter text to convert to speech:", placeholder="Hello, this is a test message")
        voice_speed = st.slider("Voice Speed:", 0.5, 2.0, 1.0, 0.1)
        
        if st.button("🔊 Convert to Speech", key="tts_btn"):
            if text_input:
                try:
                    if PYTTSX3_AVAILABLE:
                        speak(text_input)
                        st.markdown('<div class="success-message">✅ Text converted to speech successfully!</div>', unsafe_allow_html=True)
                    else:
                        st.warning("Text-to-speech is disabled as pyttsx3 is not available.")
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter some text")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Speech to Text":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🎤 Speech to Text</h3>', unsafe_allow_html=True)
        
        st.info("Click the button and speak into your microphone")
        
        if st.button("🎤 Start Recording", key="stt_btn"):
            try:
                if SPEECH_RECOGNITION_AVAILABLE:
                    r = sr.Recognizer()
                    with sr.Microphone() as source:
                        st.info("Listening... Speak now!")
                        audio = r.listen(source, timeout=5)
                    
                    text = r.recognize_google(audio)
                    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                    st.markdown("**Recognized Text:**")
                    st.write(text)
                    st.markdown('</div>', unsafe_allow_html=True)
                    
                else:
                    st.warning("Speech-to-text is disabled as speech_recognition is not available.")
                
            except sr.UnknownValueError:
                st.warning("Could not understand audio")
            except sr.RequestError as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Read RAM":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">💾 Read RAM Information</h3>', unsafe_allow_html=True)
        
        if st.button("📊 Get RAM Info", key="ram_btn"):
            try:
                import psutil
                ram = psutil.virtual_memory()
                
                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                st.markdown("**RAM Information:**")
                st.write(f"**Total RAM:** {ram.total / (1024**3):.2f} GB")
                st.write(f"**Available RAM:** {ram.available / (1024**3):.2f} GB")
                st.write(f"**Used RAM:** {ram.used / (1024**3):.2f} GB")
                st.write(f"**RAM Usage:** {ram.percent:.1f}%")
                st.write(f"**Free RAM:** {ram.free / (1024**3):.2f} GB")
                
                # RAM usage chart
                st.progress(ram.percent / 100)
                st.markdown('</div>', unsafe_allow_html=True)
            except ImportError:
                st.error("❌ psutil not available. Install with: pip install psutil")
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Send WhatsApp without Contact":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📱 Send WhatsApp without Saving Contact</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python WhatsApp Automation without Contact:**
        
        ```python
        import pywhatkit as py
        import time
        
        def send_whatsapp_without_contact(phone_number, message):
            # Remove any non-digit characters
            clean_number = ''.join(filter(str.isdigit, phone_number))
            
            # Add country code if not present
            if not clean_number.startswith('91'):  # India
                clean_number = '91' + clean_number
            
            # Format for pywhatkit
            formatted_number = '+' + clean_number
            
            try:
                # Send message
                py.sendwhatmsg_instantly(formatted_number, message, 10, True, 3)
                print(f"Message sent to {formatted_number}")
                return True
            except Exception as e:
                print(f"Error: {e}")
                return False
        
        # Usage
        phone = "9876543210"  # Without country code
        message = "Hello from Python!"
        send_whatsapp_without_contact(phone, message)
        ```
        
        **Alternative Method using Selenium:**
        ```python
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        
        def send_whatsapp_selenium(phone, message):
            # Open WhatsApp Web
            driver = webdriver.Chrome()
            driver.get("https://web.whatsapp.com/")
            
            # Wait for QR scan
            input("Scan QR code and press Enter...")
            
            # Direct message URL
            url = f"https://web.whatsapp.com/send?phone={phone}&text={message}"
            driver.get(url)
            
            # Wait for send button and click
            send_button = WebDriverWait(driver, 20).until(
                EC.element_to_be_clickable((By.XPATH, "//span[@data-icon='send']"))
            )
            send_button.click()
            
            time.sleep(3)
            driver.quit()
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Send SMS":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📱 Send SMS using Python</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python SMS Automation:**
        
        **1. Using Twilio (Recommended):**
        ```python
        from twilio.rest import Client
        
        def send_sms_twilio(to_number, message):
            # Your Twilio credentials
            account_sid = 'your_account_sid'
            auth_token = 'your_auth_token'
            from_number = 'your_twilio_number'
            
            client = Client(account_sid, auth_token)
            
            try:
                message = client.messages.create(
                    body=message,
                    from_=from_number,
                    to=to_number
                )
                print(f"SMS sent! SID: {message.sid}")
                return True
            except Exception as e:
                print(f"Error: {e}")
                return False
        
        # Usage
        send_sms_twilio('+1234567890', 'Hello from Python!')
        ```
        
        **2. Using Free SMS APIs:**
        ```python
        import requests
        
        def send_sms_free(phone, message):
            # Example using TextBelt (free tier)
            url = "https://textbelt.com/text"
            data = {
                'phone': phone,
                'message': message,
                'key': 'your_api_key'
            }
            
            response = requests.post(url, data=data)
            result = response.json()
            
            if result['success']:
                print("SMS sent successfully!")
                return True
            else:
                print(f"Error: {result['error']}")
                return False
        ```
        
        **3. Using Email to SMS Gateways:**
        ```python
        import smtplib
        from email.mime.text import MIMEText
        
        def send_sms_email(carrier_gateway, phone, message):
            # Carrier SMS gateways
            carriers = {
                'att': '@txt.att.net',
                'tmobile': '@tmomail.net',
                'verizon': '@vtext.com',
                'sprint': '@messaging.sprintpcs.com'
            }
            
            if carrier_gateway in carriers:
                to_email = f"{phone}{carriers[carrier_gateway]}"
                
                msg = MIMEText(message)
                msg['Subject'] = 'SMS from Python'
                msg['From'] = 'your_email@gmail.com'
                msg['To'] = to_email
                
                # Send email
                server = smtplib.SMTP('smtp.gmail.com', 587)
                server.starttls()
                server.login('your_email@gmail.com', 'your_password')
                server.send_message(msg)
                server.quit()
                
                print("SMS sent via email gateway!")
                return True
            else:
                print("Invalid carrier gateway")
                return False
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Google Search":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔍 Google Search with Python</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python Google Search Automation:**
        
        **1. Using Google Search API:**
        ```python
        from googlesearch import search
        import requests
        from bs4 import BeautifulSoup
        
        def google_search(query, num_results=10):
            results = []
            
            try:
                # Search Google
                search_results = search(query, num_results=num_results)
                
                for url in search_results:
                    try:
                        # Get page content
                        response = requests.get(url, timeout=5)
                        soup = BeautifulSoup(response.content, 'html.parser')
                        
                        # Extract title and description
                        title = soup.title.string if soup.title else "No title"
                        description = soup.find('meta', {'name': 'description'})
                        desc = description['content'] if description else "No description"
                        
                        results.append({
                            'url': url,
                            'title': title,
                            'description': desc
                        })
                    except:
                        continue
                        
                return results
            except Exception as e:
                print(f"Error: {e}")
                return []
        
        # Usage
        query = "Python programming tutorials"
        results = google_search(query, 5)
        
        for result in results:
            print(f"Title: {result['title']}")
            print(f"URL: {result['url']}")
            print(f"Description: {result['description']}")
            print("-" * 50)
        ```
        
        **2. Using Selenium for Advanced Search:**
        ```python
        from selenium import webdriver
        from selenium.webdriver.common.by import By
        from selenium.webdriver.common.keys import Keys
        
        def google_search_selenium(query):
            driver = webdriver.Chrome()
            driver.get("https://www.google.com")
            
            # Find search box
            search_box = driver.find_element(By.NAME, "q")
            search_box.send_keys(query)
            search_box.send_keys(Keys.RETURN)
            
            # Wait for results
            import time
            time.sleep(2)
            
            # Extract results
            results = []
            search_results = driver.find_elements(By.CSS_SELECTOR, "div.g")
            
            for result in search_results[:10]:
                try:
                    title = result.find_element(By.CSS_SELECTOR, "h3").text
                    link = result.find_element(By.CSS_SELECTOR, "a").get_attribute("href")
                    snippet = result.find_element(By.CSS_SELECTOR, "div.VwiC3b").text
                    
                    results.append({
                        'title': title,
                        'link': link,
                        'snippet': snippet
                    })
                except:
                    continue
            
            driver.quit()
            return results
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Post to Social Media":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📱 Post to Social Media Platforms</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python Social Media Automation:**
        
        **1. Twitter/X Posting:**
        ```python
        import tweepy
        
        def post_to_twitter(message, image_path=None):
            # Twitter API credentials
            consumer_key = "your_consumer_key"
            consumer_secret = "your_consumer_secret"
            access_token = "your_access_token"
            access_token_secret = "your_access_token_secret"
            
            # Authenticate
            auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
            auth.set_access_token(access_token, access_token_secret)
            api = tweepy.API(auth)
            
            try:
                if image_path:
                    # Upload image first
                    media = api.media_upload(image_path)
                    # Post with image
                    api.update_status(message, media_ids=[media.media_id])
                else:
                    # Post text only
                    api.update_status(message)
                
                print("Tweet posted successfully!")
                return True
            except Exception as e:
                print(f"Error: {e}")
                return False
        
        # Usage
        post_to_twitter("Hello from Python! 🐍 #Python #Automation")
        ```
        
        **2. Instagram Posting:**
        ```python
        from instagrapi import Client
        
        def post_to_instagram(image_path, caption):
            # Instagram credentials
            username = "your_username"
            password = "your_password"
            
            # Create client
            client = Client()
            client.login(username, password)
            
            try:
                # Upload photo
                media = client.photo_upload(image_path, caption=caption)
                print(f"Instagram post uploaded! ID: {media.id}")
                return True
            except Exception as e:
                print(f"Error: {e}")
                return False
        
        # Usage
        post_to_instagram("photo.jpg", "Amazing photo! 📸 #Instagram #Python")
        ```
        
        **3. Facebook Posting:**
        ```python
        import facebook
        
        def post_to_facebook(message, image_path=None):
            # Facebook access token
            access_token = "your_access_token"
            
            # Create Graph API object
            graph = facebook.GraphAPI(access_token)
            
            try:
                if image_path:
                    # Post with image
                    with open(image_path, 'rb') as image:
                        graph.put_photo(image, message=message)
                else:
                    # Post text only
                    graph.put_object("me", "feed", message=message)
                
                print("Facebook post created!")
                return True
            except Exception as e:
                print(f"Error: {e}")
                return False
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Download Website Data":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🌐 Download Entire Website Data</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python Website Data Downloader:**
        
        **1. Complete Website Scraper:**
        ```python
        import requests
        from bs4 import BeautifulSoup
        import os
        import urllib.parse
        from urllib.parse import urljoin, urlparse
        
        class WebsiteDownloader:
            def __init__(self, base_url, output_dir="downloaded_site"):
                self.base_url = base_url
                self.output_dir = output_dir
                self.visited_urls = set()
                self.session = requests.Session()
                self.session.headers.update({
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
                })
                
                # Create output directory
                os.makedirs(output_dir, exist_ok=True)
                os.makedirs(f"{output_dir}/css", exist_ok=True)
                os.makedirs(f"{output_dir}/js", exist_ok=True)
                os.makedirs(f"{output_dir}/images", exist_ok=True)
            
            def download_page(self, url, depth=0, max_depth=3):
                if depth > max_depth or url in self.visited_urls:
                    return
                
                self.visited_urls.add(url)
                
                try:
                    response = self.session.get(url, timeout=10)
                    response.raise_for_status()
                    
                    soup = BeautifulSoup(response.content, 'html.parser')
                    
                    # Save HTML
                    filename = self.get_filename(url)
                    with open(f"{self.output_dir}/{filename}", 'w', encoding='utf-8') as f:
                        f.write(str(soup))
                    
                    # Download CSS files
                    for css in soup.find_all('link', rel='stylesheet'):
                        css_url = urljoin(url, css.get('href'))
                        self.download_file(css_url, 'css')
                    
                    # Download JavaScript files
                    for js in soup.find_all('script', src=True):
                        js_url = urljoin(url, js.get('src'))
                        self.download_file(js_url, 'js')
                    
                    # Download images
                    for img in soup.find_all('img'):
                        img_url = urljoin(url, img.get('src'))
                        self.download_file(img_url, 'images')
                    
                    # Find and download linked pages
                    if depth < max_depth:
                        for link in soup.find_all('a', href=True):
                            link_url = urljoin(url, link.get('href'))
                            if self.is_same_domain(link_url):
                                self.download_page(link_url, depth + 1, max_depth)
                    
                    print(f"Downloaded: {url}")
                    
                except Exception as e:
                    print(f"Error downloading {url}: {e}")
            
            def download_file(self, url, file_type):
                try:
                    response = self.session.get(url, timeout=10)
                    response.raise_for_status()
                    
                    filename = self.get_filename(url)
                    filepath = f"{self.output_dir}/{file_type}/{filename}"
                    
                    with open(filepath, 'wb') as f:
                        f.write(response.content)
                        
                except Exception as e:
                    print(f"Error downloading file {url}: {e}")
            
            def get_filename(self, url):
                parsed = urlparse(url)
                path = parsed.path
                if not path or path.endswith('/'):
                    path += 'index.html'
                elif '.' not in os.path.basename(path):
                    path += '.html'
                
                filename = os.path.basename(path)
                if not filename:
                    filename = 'index.html'
                
                return filename
            
            def is_same_domain(self, url):
                return urlparse(url).netloc == urlparse(self.base_url).netloc
        
        # Usage
        downloader = WebsiteDownloader("https://example.com")
        downloader.download_page("https://example.com")
        ```
        
        **2. Simple Page Downloader:**
        ```python
        import requests
        from bs4 import BeautifulSoup
        import os
        
        def download_webpage(url, filename="page.html"):
            try:
                # Get page content
                response = requests.get(url)
                response.raise_for_status()
                
                # Save HTML
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(response.text)
                
                print(f"Page downloaded to {filename}")
                
                # Parse and extract links
                soup = BeautifulSoup(response.content, 'html.parser')
                links = soup.find_all('a', href=True)
                
                print(f"Found {len(links)} links:")
                for link in links[:10]:  # Show first 10
                    print(f"- {link.get('href')}")
                    
            except Exception as e:
                print(f"Error: {e}")
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Tuple vs List":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📚 Tuple vs List - Technical Differences</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python Tuple vs List Comparison:**
        
        **1. Syntax and Creation:**
        ```python
        # Lists
        my_list = [1, 2, 3, 4, 5]
        my_list = list([1, 2, 3])
        
        # Tuples
        my_tuple = (1, 2, 3, 4, 5)
        my_tuple = tuple([1, 2, 3])
        ```
        
        **2. Mutability:**
        ```python
        # Lists are mutable
        my_list = [1, 2, 3]
        my_list[0] = 10        # ✅ Allowed
        my_list.append(4)       # ✅ Allowed
        my_list.remove(2)       # ✅ Allowed
        
        # Tuples are immutable
        my_tuple = (1, 2, 3)
        # my_tuple[0] = 10     # ❌ TypeError
        # my_tuple.append(4)    # ❌ AttributeError
        ```
        
        **3. Performance Comparison:**
        ```python
        import time
        import sys
        
        # Memory usage
        my_list = [1, 2, 3, 4, 5]
        my_tuple = (1, 2, 3, 4, 5)
        
        print(f"List memory: {sys.getsizeof(my_list)} bytes")
        print(f"Tuple memory: {sys.getsizeof(my_tuple)} bytes")
        
        # Creation time
        start = time.time()
        for _ in range(1000000):
            [1, 2, 3, 4, 5]
        list_time = time.time() - start
        
        start = time.time()
        for _ in range(1000000):
            (1, 2, 3, 4, 5)
        tuple_time = time.time() - start
        
        print(f"List creation time: {list_time:.4f} seconds")
        print(f"Tuple creation time: {tuple_time:.4f} seconds")
        ```
        
        **4. Use Cases:**
        ```python
        # Lists - When you need to modify data
        user_permissions = ['read', 'write', 'execute']
        user_permissions.append('delete')      # Add permission
        user_permissions.remove('write')      # Remove permission
        
        # Tuples - When data should be immutable
        coordinates = (10, 20)                # Point coordinates
        rgb_color = (255, 128, 0)            # Color values
        person = ('John', 'Doe', 30)         # Person record
        
        # Tuples as dictionary keys
        point_dict = {(0, 0): 'origin', (1, 1): 'diagonal'}
        
        # Tuples in sets
        point_set = {(0, 0), (1, 1), (2, 2)}
        ```
        
        **5. Advanced Differences:**
        ```python
        # List comprehension
        squares_list = [x**2 for x in range(5)]
        
        # Tuple comprehension (generator expression)
        squares_tuple = tuple(x**2 for x in range(5))
        
        # Unpacking
        a, b, c = [1, 2, 3]     # List unpacking
        x, y, z = (4, 5, 6)     # Tuple unpacking
        
        # Nested structures
        nested_list = [[1, 2], [3, 4], [5, 6]]
        nested_tuple = ((1, 2), (3, 4), (5, 6))
        
        # Modifying nested list
        nested_list[0][0] = 10   # ✅ Allowed
        
        # Modifying nested tuple
        # nested_tuple[0][0] = 10  # ❌ TypeError
        ```
        
        **6. When to Use Each:**
        
        **Use Lists when:**
        - You need to modify the collection
        - You're building a collection incrementally
        - You need to add/remove elements
        - You're working with homogeneous data
        
        **Use Tuples when:**
        - Data should be immutable
        - You're using as dictionary keys
        - You're returning multiple values from functions
        - You're working with heterogeneous data
        - Performance is critical
        
        **7. Performance Tips:**
        ```python
        # Use tuples for small, fixed collections
        small_data = (1, 2, 3)  # Faster than [1, 2, 3]
        
        # Use lists for large, dynamic collections
        large_data = [i for i in range(1000)]
        
        # Convert to tuple when you're done modifying
        dynamic_list = [1, 2, 3, 4, 5]
        # ... modify list ...
        final_data = tuple(dynamic_list)  # Make immutable
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Create Digital Image":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🎨 Create Digital Images with Python</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python Digital Image Creation:**
        
        **1. Using PIL/Pillow:**
        ```python
        from PIL import Image, ImageDraw, ImageFont
        import numpy as np
        
        def create_basic_image():
            # Create blank image
            width, height = 800, 600
            image = Image.new('RGB', (width, height), color='white')
            
            # Get drawing context
            draw = ImageDraw.Draw(image)
            
            # Draw shapes
            draw.rectangle([100, 100, 300, 200], fill='blue', outline='black')
            draw.ellipse([400, 100, 600, 200], fill='red', outline='black')
            draw.line([100, 300, 700, 300], fill='green', width=5)
            
            # Add text
            try:
                font = ImageFont.truetype("arial.ttf", 36)
            except:
                font = ImageFont.load_default()
            
            draw.text((100, 400), "Hello Python!", fill='purple', font=font)
            
            # Save image
            image.save("basic_image.png")
            print("Basic image created!")
        
        def create_gradient_image():
            # Create gradient
            width, height = 400, 400
            image = Image.new('RGB', (width, height))
            
            for x in range(width):
                for y in range(height):
                    # Create rainbow gradient
                    r = int(255 * x / width)
                    g = int(255 * y / height)
                    b = int(255 * (x + y) / (width + height))
                    
                    image.putpixel((x, y), (r, g, b))
            
            image.save("gradient.png")
            print("Gradient image created!")
        
        def create_pattern_image():
            # Create geometric pattern
            size = 400
            image = Image.new('RGB', (size, size), 'white')
            draw = ImageDraw.Draw(image)
            
            # Draw grid pattern
            for i in range(0, size, 50):
                draw.line([(i, 0), (i, size)], fill='gray', width=1)
                draw.line([(0, i), (size, i)], fill='gray', width=1)
            
            # Draw circles at intersections
            for i in range(0, size, 50):
                for j in range(0, size, 50):
                    draw.ellipse([i-10, j-10, i+10, j+10], fill='red')
            
            image.save("pattern.png")
            print("Pattern image created!")
        ```
        
        **2. Using Matplotlib:**
        ```python
        import matplotlib.pyplot as plt
        import numpy as np
        
        def create_matplotlib_image():
            # Create figure
            fig, ax = plt.subplots(figsize=(10, 8))
            
            # Generate data
            x = np.linspace(0, 10, 100)
            y1 = np.sin(x)
            y2 = np.cos(x)
            
            # Plot data
            ax.plot(x, y1, label='sin(x)', color='blue', linewidth=2)
            ax.plot(x, y2, label='cos(x)', color='red', linewidth=2)
            
            # Customize
            ax.set_title('Trigonometric Functions', fontsize=16)
            ax.set_xlabel('x', fontsize=12)
            ax.set_ylabel('y', fontsize=12)
            ax.legend()
            ax.grid(True, alpha=0.3)
            
            # Save
            plt.savefig('trig_functions.png', dpi=300, bbox_inches='tight')
            plt.show()
        
        def create_heatmap():
            # Generate random data
            data = np.random.rand(20, 20)
            
            # Create heatmap
            plt.figure(figsize=(8, 6))
            plt.imshow(data, cmap='viridis')
            plt.colorbar()
            plt.title('Random Heatmap')
            plt.savefig('heatmap.png', dpi=300, bbox_inches='tight')
            plt.show()
        ```
        
        **3. Using OpenCV:**
        ```python
        import cv2
        import numpy as np
        
        def create_opencv_image():
            # Create blank image
            height, width = 600, 800
            image = np.zeros((height, width, 3), dtype=np.uint8)
            
            # Draw shapes
            cv2.rectangle(image, (100, 100), (300, 200), (255, 0, 0), -1)
            cv2.circle(image, (500, 150), 50, (0, 255, 0), -1)
            cv2.line(image, (100, 300), (700, 300), (0, 0, 255), 5)
            
            # Add text
            font = cv2.FONT_HERSHEY_SIMPLEX
            cv2.putText(image, 'OpenCV Python', (200, 500), font, 2, (255, 255, 255), 3)
            
            # Save image
            cv2.imwrite('opencv_image.png', image)
            print("OpenCV image created!")
        
        def create_animated_image():
            # Create animation frames
            frames = []
            for i in range(30):
                # Create frame
                frame = np.zeros((400, 400, 3), dtype=np.uint8)
                
                # Animate circle position
                x = int(200 + 150 * np.cos(i * 0.2))
                y = int(200 + 150 * np.sin(i * 0.2))
                
                cv2.circle(frame, (x, y), 30, (0, 255, 255), -1)
                frames.append(frame)
            
            # Save as video
            fourcc = cv2.VideoWriter_fourcc(*'mp4v')
            out = cv2.VideoWriter('animation.mp4', fourcc, 10, (400, 400))
            
            for frame in frames:
                out.write(frame)
            
            out.release()
            print("Animation video created!")
        ```
        
        **4. Advanced Image Creation:**
        ```python
        def create_fractal_image():
            # Mandelbrot set
            width, height = 800, 600
            image = Image.new('RGB', (width, height))
            
            for x in range(width):
                for y in range(height):
                    # Convert pixel to complex number
                    zx = (x - width/2) * 4 / width
                    zy = (y - height/2) * 4 / height
                    
                    c = complex(zx, zy)
                    z = 0
                    
                    # Calculate Mandelbrot
                    for i in range(100):
                        z = z*z + c
                        if abs(z) > 2:
                            break
                    
                    # Color based on iteration count
                    color = int(255 * i / 100)
                    image.putpixel((x, y), (color, color, color))
            
            image.save("fractal.png")
            print("Fractal image created!")
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif task == "Face Swap":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔄 Face Swap Between Two Images</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Python Face Swapping:**
        
        **1. Using OpenCV and dlib:**
        ```python
        import cv2
        import dlib
        import numpy as np
        from PIL import Image
        
        def face_swap(image1_path, image2_path, output_path):
            # Load images
            img1 = cv2.imread(image1_path)
            img2 = cv2.imread(image2_path)
            
            # Initialize face detector and landmark predictor
            detector = dlib.get_frontal_face_detector()
            predictor = dlib.shape_predictor("shape_predictor_68_face_landmarks.dat")
            
            # Detect faces
            faces1 = detector(img1)
            faces2 = detector(img2)
            
            if len(faces1) == 0 or len(faces2) == 0:
                print("No faces detected in one or both images")
                return
            
            # Get landmarks for first face in each image
            landmarks1 = predictor(img1, faces1[0])
            landmarks2 = predictor(img2, faces2[0])
            
            # Convert landmarks to numpy array
            points1 = np.array([[p.x, p.y] for p in landmarks1.parts()])
            points2 = np.array([[p.x, p.y] for p in landmarks2.parts()])
            
            # Calculate transformation matrix
            transform_matrix = cv2.estimateAffinePartial2D(points2, points1)[0]
            
            # Apply transformation to second image
            warped_img2 = cv2.warpAffine(img2, transform_matrix, (img1.shape[1], img1.shape[0]))
            
            # Create mask for face region
            hull = cv2.convexHull(points1)
            mask = np.zeros(img1.shape[:2], dtype=np.uint8)
            cv2.fillPoly(mask, [hull], 255)
            
            # Blend images
            mask_3d = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR) / 255.0
            result = img1 * (1 - mask_3d) + warped_img2 * mask_3d
            
            # Save result
            cv2.imwrite(output_path, result.astype(np.uint8))
            print(f"Face swap completed! Saved to {output_path}")
        
        # Usage
        face_swap("person1.jpg", "person2.jpg", "face_swap_result.jpg")
        ```
        
        **2. Using Deep Learning (FaceSwap-GAN):**
        ```python
        import torch
        import torch.nn as nn
        import torchvision.transforms as transforms
        from PIL import Image
        
        class FaceSwapModel(nn.Module):
            def __init__(self):
                super(FaceSwapModel, self).__init__()
                # Define encoder-decoder architecture
                self.encoder = nn.Sequential(
                    nn.Conv2d(3, 64, 3, padding=1),
                    nn.ReLU(),
                    nn.Conv2d(64, 128, 3, padding=1),
                    nn.ReLU(),
                    nn.MaxPool2d(2, 2)
                )
                
                self.decoder = nn.Sequential(
                    nn.ConvTranspose2d(128, 64, 2, stride=2),
                    nn.ReLU(),
                    nn.Conv2d(64, 3, 3, padding=1),
                    nn.Tanh()
                )
            
            def forward(self, x):
                x = self.encoder(x)
                x = self.decoder(x)
                return x
        
        def advanced_face_swap(img1_path, img2_path, model_path=None):
            # Load images
            transform = transforms.Compose([
                transforms.Resize((256, 256)),
                transforms.ToTensor(),
                transforms.Normalize([0.5, 0.5, 0.5], [0.5, 0.5, 0.5])
            ])
            
            img1 = transform(Image.open(img1_path)).unsqueeze(0)
            img2 = transform(Image.open(img2_path)).unsqueeze(0)
            
            # Initialize model
            model = FaceSwapModel()
            if model_path:
                model.load_state_dict(torch.load(model_path))
            
            model.eval()
            
            with torch.no_grad():
                # Generate face swap
                swapped = model(img2)
                
                # Convert back to image
                swapped_img = transforms.ToPILImage()(swapped.squeeze(0))
                swapped_img.save("advanced_face_swap.jpg")
                
                print("Advanced face swap completed!")
        ```
        
        **3. Simple Color Transfer Method:**
        ```python
        def simple_face_swap(img1_path, img2_path):
            # Load images
            img1 = cv2.imread(img1_path)
            img2 = cv2.imread(img2_path)
            
            # Detect faces
            face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
            
            faces1 = face_cascade.detectMultiScale(img1, 1.1, 4)
            faces2 = face_cascade.detectMultiScale(img2, 1.1, 4)
            
            if len(faces1) == 0 or len(faces2) == 0:
                print("No faces detected")
                return
            
            # Get face regions
            x1, y1, w1, h1 = faces1[0]
            x2, y2, w2, h2 = faces2[0]
            
            # Extract face regions
            face1 = img1[y1:y1+h1, x1:x1+w1]
            face2 = img2[y2:y2+h2, x2:x2+w2]
            
            # Resize face2 to match face1
            face2_resized = cv2.resize(face2, (w1, h1))
            
            # Replace face in first image
            img1[y1:y1+h1, x1:x1+w1] = face2_resized
            
            # Save result
            cv2.imwrite("simple_face_swap.jpg", img1)
            print("Simple face swap completed!")
        ```
        
        **4. Installation Requirements:**
        ```bash
        pip install opencv-python
        pip install dlib
        pip install numpy
        pip install pillow
        pip install torch torchvision
        ```
        
        **5. Usage Examples:**
        ```python
        # Basic face swap
        face_swap("photo1.jpg", "photo2.jpg", "result.jpg")
        
        # Advanced face swap
        advanced_face_swap("photo1.jpg", "photo2.jpg", "model.pth")
        
        # Simple face swap
        simple_face_swap("photo1.jpg", "photo2.jpg")
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Web Development Arsenal
elif selected == "🌐 Web Development Arsenal":
    st.markdown('<h2 class="cyber-header">🌐 Web Development Arsenal</h2>', unsafe_allow_html=True)
    
    web_task = st.selectbox("Choose Web Task:", [
        "HTML Editor", "JavaScript Console", "CSS Generator", "Web Scraper", "Code Validator"
    ])
    
    if web_task == "HTML Editor":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📝 HTML Editor</h3>', unsafe_allow_html=True)
        
        html_code = st.text_area("HTML Code:", placeholder="<html><body><h1>Hello World</h1></body></html>", height=200)
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔍 Preview HTML", key="preview_html_btn"):
                if html_code:
                    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                    st.markdown("**HTML Preview:**")
                    st.markdown(html_code, unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.warning("Please enter HTML code")
        
        with col2:
            if st.button("📋 Copy HTML", key="copy_html_btn"):
                if html_code:
                    st.write("HTML code copied to clipboard!")
                    st.code(html_code, language="html")
                else:
                    st.warning("Please enter HTML code")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif web_task == "JavaScript Console":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">⚡ JavaScript Console</h3>', unsafe_allow_html=True)
        
        js_code = st.text_area("JavaScript Code:", placeholder="console.log('Hello World');", height=150)
        
        if st.button("🚀 Run JavaScript", key="run_js_btn"):
            if js_code:
                try:
                    # Create a simple JavaScript execution environment
                    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                    st.markdown("**JavaScript Execution:**")
                    st.info("JavaScript execution in Streamlit is limited. Here's your code:")
                    st.code(js_code, language="javascript")
                    st.markdown("**Note:** For full JavaScript execution, use browser developer tools")
                    st.markdown('</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter JavaScript code")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif web_task == "CSS Generator":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🎨 CSS Generator</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            element = st.text_input("CSS Selector:", placeholder=".my-button")
            background_color = st.color_picker("Background Color:", "#00ffff")
            text_color = st.color_picker("Text Color:", "#000000")
            border_radius = st.slider("Border Radius:", 0, 50, 10)
        
        with col2:
            padding = st.slider("Padding:", 5, 50, 15)
            font_size = st.slider("Font Size:", 12, 32, 16)
            box_shadow = st.checkbox("Add Box Shadow")
            hover_effect = st.checkbox("Add Hover Effect")
        
        if st.button("🎨 Generate CSS", key="generate_css_btn"):
            if element:
                css_code = f"""
{element} {{
    background-color: {background_color};
    color: {text_color};
    border-radius: {border_radius}px;
    padding: {padding}px;
    font-size: {font_size}px;
    border: none;
    cursor: pointer;
    transition: all 0.3s ease;
"""
                
                if box_shadow:
                    css_code += f"    box-shadow: 0 4px 8px rgba(0,0,0,0.2);\n"
                
                if hover_effect:
                    css_code += f"""    }}
{element}:hover {{
    transform: translateY(-2px);
    box-shadow: 0 6px 12px rgba(0,0,0,0.3);
"""
                
                css_code += "}"
                
                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                st.markdown("**Generated CSS:**")
                st.code(css_code, language="css")
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter a CSS selector")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif web_task == "Web Scraper":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔍 Web Scraper</h3>', unsafe_allow_html=True)
        
        url = st.text_input("Enter URL to scrape:", placeholder="https://example.com")
        
        if st.button("🔍 Scrape Website", key="scrape_web_btn"):
            if url:
                if not BEAUTIFULSOUP_AVAILABLE:
                    st.error("❌ BeautifulSoup is not available. Please install beautifulsoup4.")
                else:
                    try:
                        headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
                        response = requests.get(url, headers=headers, timeout=10)
                        response.raise_for_status()
                        
                        soup = BeautifulSoup(response.content, 'html.parser')
                        
                        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                        st.markdown("**Page Information:**")
                        st.write(f"**Title:** {soup.title.string if soup.title else 'No title found'}")
                        st.write(f"**Status Code:** {response.status_code}")
                        st.write(f"**Content Length:** {len(response.content)} characters")
                        
                        # Extract links
                        links = soup.find_all('a', href=True)
                        if links:
                            st.write(f"**Number of Links:** {len(links)}")
                            st.write("**Sample Links:**")
                            for link in links[:5]:
                                st.write(f"- {link.text.strip()}: {link['href']}")
                        
                        # Extract text content
                        text_content = soup.get_text()
                        st.write("**Content Preview:**")
                        st.text(text_content[:1000] + "..." if len(text_content) > 1000 else text_content)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                    except Exception as e:
                        st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter a URL")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif web_task == "Code Validator":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">✅ Code Validator</h3>', unsafe_allow_html=True)
        
        code_type = st.selectbox("Code Type:", ["HTML", "CSS", "JavaScript"])
        code_input = st.text_area("Paste your code here:", height=200)
        
        if st.button("✅ Validate Code", key="validate_code_btn"):
            if code_input:
                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                st.markdown("**Code Validation:**")
                
                if code_type == "HTML":
                    # Basic HTML validation
                    if "<html" in code_input.lower() and "</html>" in code_input.lower():
                        st.success("✅ Basic HTML structure detected")
                    else:
                        st.warning("⚠️ HTML structure may be incomplete")
                    
                    # Check for common tags
                    tags = ["<head>", "<body>", "<title>"]
                    for tag in tags:
                        if tag in code_input:
                            st.success(f"✅ {tag} tag found")
                        else:
                            st.warning(f"⚠️ {tag} tag missing")
                
                elif code_type == "CSS":
                    # Basic CSS validation
                    if "{" in code_input and "}" in code_input:
                        st.success("✅ CSS syntax structure detected")
                    else:
                        st.warning("⚠️ CSS syntax may be incorrect")
                
                elif code_type == "JavaScript":
                    # Basic JS validation
                    if ";" in code_input or "}" in code_input:
                        st.success("✅ JavaScript syntax structure detected")
                    else:
                        st.warning("⚠️ JavaScript syntax may be incomplete")
                
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter code to validate")
        st.markdown('</div>', unsafe_allow_html=True)

# Linux Command Center
elif selected == "🐧 Linux Command Center":
    st.markdown('<h2 class="cyber-header">🐧 Linux Command Center</h2>', unsafe_allow_html=True)
    
    linux_task = st.selectbox("Linux Task:", [
        "SSH Connection Manager", "Linux Blog Post", "GUI Program Commands", "Change Program Icons", 
        "Add Terminals & GUI", "Communication via Terminal", "Process Control Signals"
    ])
    
    if linux_task == "SSH Connection Manager":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">SSH Connection Manager</h3>', unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        with col1:
            hostname = st.text_input("Hostname:", placeholder="192.168.1.100")
            username = st.text_input("Username:", placeholder="root")
        
        with col2:
            password = st.text_input("Password:", type="password")
            port = st.number_input("Port:", value=22, min_value=1, max_value=65535)
        
        if st.button("🔌 Connect to Linux", key="ssh_btn"):
            if PARAMIKO_AVAILABLE and hostname and username and password:
                try:
                    ssh = paramiko.SSHClient()
                    ssh.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                    ssh.connect(hostname, port=port, username=username, password=password)
                    st.markdown('<div class="success-message">✅ SSH connection established successfully!</div>', unsafe_allow_html=True)
                    
                    # Command execution
                    command = st.text_input("Enter Linux command:", placeholder="ls -la")
                    if st.button("🚀 Execute Command", key="exec_btn"):
                        if command:
                            stdin, stdout, stderr = ssh.exec_command(command)
                            output = stdout.read().decode()
                            error = stderr.read().decode()
                            
                            if output:
                                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                                st.markdown("**Command Output:**")
                                st.code(output, language="bash")
                                st.markdown('</div>', unsafe_allow_html=True)
                            
                            if error:
                                st.markdown(f'<div class="error-message">❌ Error: {error}</div>', unsafe_allow_html=True)
                    
                    ssh.close()
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Connection failed: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please fill in all connection details or SSH is not available.")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif linux_task == "Linux Blog Post":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📝 Companies Using Linux - Blog Post</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Why Companies Use Linux and Their Benefits:**
        
        **1. Google (Android, Chrome OS, Servers)**
        - **Why:** Open-source, customizable, secure
        - **Benefits:** Cost-effective, full control, massive community support
        
        **2. Amazon (AWS Infrastructure)**
        - **Why:** Stability, scalability, cost-efficiency
        - **Benefits:** 99.99% uptime, handles millions of requests, reduced licensing costs
        
        **3. Netflix (Streaming Platform)**
        - **Why:** Performance, reliability, cost savings
        - **Benefits:** Handles 125+ million subscribers, 15% of global internet traffic
        
        **4. Facebook/Meta (Social Media Platforms)**
        - **Why:** Customization, performance, cost
        - **Benefits:** Scales to billions of users, custom kernel optimizations
        
        **5. Tesla (Automotive Systems)**
        - **Why:** Real-time capabilities, security, customization
        - **Benefits:** Vehicle safety, over-the-air updates, cost control
        
        **6. IBM (Enterprise Solutions)**
        - **Why:** Enterprise-grade support, security, reliability
        - **Benefits:** Hybrid cloud solutions, AI/ML capabilities, compliance
        
        **7. Microsoft (Azure, WSL)**
        - **Why:** Performance, developer productivity, cost
        - **Benefits:** Better performance than Windows, developer tools integration
        
        **Key Benefits Across Companies:**
        - **Cost Savings:** No licensing fees, reduced hardware requirements
        - **Security:** Open-source transparency, rapid security patches
        - **Performance:** Optimized for specific workloads, better resource utilization
        - **Flexibility:** Customizable kernel, package management, deployment options
        - **Community:** Large developer community, extensive documentation
        - **Scalability:** Handles massive workloads, cloud-native architecture
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif linux_task == "GUI Program Commands":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🖥️ GUI Programs and Their Terminal Commands</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **5 Popular Linux GUI Programs and Their Terminal Commands:**
        
        **1. Firefox Browser**
        - **GUI:** Firefox Web Browser
        - **Terminal Command:** `firefox` or `firefox --new-window`
        - **Background:** Uses X11/Wayland display server, GTK toolkit
        
        **2. GIMP Image Editor**
        - **GUI:** GIMP (GNU Image Manipulation Program)
        - **Terminal Command:** `gimp` or `gimp image.jpg`
        - **Background:** GTK-based, supports batch processing via scripts
        
        **3. LibreOffice Writer**
        - **GUI:** LibreOffice Document Editor
        - **Terminal Command:** `libreoffice --writer` or `soffice --writer document.odt`
        - **Background:** Java-based, command-line conversion tools available
        
        **4. VLC Media Player**
        - **GUI:** VLC Video Player
        - **Terminal Command:** `vlc` or `vlc video.mp4 --intf ncurses`
        - **Background:** Command-line interface available, supports headless operation
        
        **5. File Manager (Nautilus/Dolphin)**
        - **GUI:** File Browser
        - **Terminal Command:** `nautilus` (GNOME) or `dolphin` (KDE) or `xdg-open .`
        - **Background:** Integrates with desktop environment, supports drag & drop
        
        **How to Find Commands:**
        - Check desktop entry files: `/usr/share/applications/`
        - Use `which` command: `which firefox`
        - Check process list: `ps aux | grep firefox`
        - Desktop integration: `xdg-open` for default applications
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif linux_task == "Change Program Icons":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🎨 Change Program Icons in Linux</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Methods to Change Program Icons:**
        
        **1. Desktop Entry Method (Recommended)**
        ```bash
        # Create custom desktop entry
        cp /usr/share/applications/firefox.desktop ~/.local/share/applications/
        
        # Edit the desktop entry
        nano ~/.local/share/applications/firefox.desktop
        ```
        
        **2. Icon File Locations**
        - System icons: `/usr/share/icons/`
        - User icons: `~/.local/share/icons/`
        - Application icons: `/usr/share/pixmaps/`
        
        **3. Supported Icon Formats**
        - PNG (recommended)
        - SVG (scalable)
        - XPM (legacy)
        - ICO (Windows compatibility)
        
        **4. Icon Sizes**
        - 16x16, 32x32, 48x48, 64x64, 128x128, 256x256, 512x512
        
        **5. Commands to Change Icons**
        ```bash
        # Update icon cache
        gtk-update-icon-cache -f -t ~/.local/share/icons/
        
        # Set custom icon for specific app
        gio set ~/.local/share/applications/app.desktop metadata::custom-icon /path/to/icon.png
        ```
        
        **6. Using Icon Themes**
        ```bash
        # Install icon theme
        sudo apt install papirus-icon-theme
        
        # Change system-wide icon theme
        gsettings set org.gnome.desktop.interface icon-theme "Papirus"
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif linux_task == "Add Terminals & GUI":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🖥️ Add More Terminals and GUI Interfaces</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Terminal Emulators:**
        
        **1. Install Additional Terminals**
        ```bash
        # Install popular terminals
        sudo apt install terminator
        sudo apt install tilix
        sudo apt install konsole
        sudo apt install xfce4-terminal
        ```
        
        **2. Terminal Features**
        - **Terminator:** Split panes, tabs, drag & drop
        - **Tilix:** Advanced tiling, custom themes
        - **Konsole:** KDE integration, profiles
        - **XFCE Terminal:** Lightweight, customizable
        
        **GUI Interface Enhancements:**
        
        **3. Desktop Environments**
        ```bash
        # Install additional desktop environments
        sudo apt install ubuntu-desktop
        sudo apt install kubuntu-desktop
        sudo apt install xubuntu-desktop
        sudo apt install lubuntu-desktop
        ```
        
        **4. Window Managers**
        ```bash
        # Install tiling window managers
        sudo apt install i3
        sudo apt install bspwm
        sudo apt install awesome
        ```
        
        **5. Display Managers**
        ```bash
        # Install display managers
        sudo apt install lightdm
        sudo apt install gdm3
        sudo apt install sddm
        ```
        
        **6. Customization Tools**
        ```bash
        # Install customization tools
        sudo apt install dconf-editor
        sudo apt install gnome-tweaks
        sudo apt install unity-tweak-tool
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif linux_task == "Communication via Terminal":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📱 Communication via Linux Terminal</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Send Communications from Linux Terminal:**
        
        **1. Email via Terminal**
        ```bash
        # Using mail command
        echo "Message body" | mail -s "Subject" recipient@email.com
        
        # Using mutt (advanced)
        sudo apt install mutt
        mutt -s "Subject" recipient@email.com < message.txt
        
        # Using sendmail
        echo "Subject: Test" | sendmail recipient@email.com
        ```
        
        **2. WhatsApp via Terminal**
        ```bash
        # Using curl with WhatsApp Web API
        curl -X POST "https://api.whatsapp.com/send" \
          -d "phone=1234567890" \
          -d "message=Hello from Linux terminal"
        
        # Using yowsup-cli (requires setup)
        sudo apt install yowsup-cli
        yowsup-cli -c config -s 1234567890 "Hello from terminal"
        ```
        
        **3. Tweet via Terminal**
        ```bash
        # Using t (Twitter CLI client)
        sudo apt install t
        t update "Hello from Linux terminal!"
        
        # Using curl with Twitter API
        curl -X POST "https://api.twitter.com/2/tweets" \
          -d "phone=1234567890" \
          -d "message=Hello from Linux terminal"
        ```
        
        **4. SMS via Terminal**
        ```bash
        # Using gammu (SMS gateway)
        sudo apt install gammu
        gammu --sendsms TEXT 1234567890 -text "Hello from Linux"
        
        # Using curl with SMS API
        curl -X POST "https://api.twilio.com/2010-04-01/Accounts/ACCOUNT/Messages" \
          -d "To=+1234567890" \
          -d "From=+0987654321" \
          -d "Body=Hello from terminal"
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif linux_task == "Process Control Signals":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">⚡ Process Control Signals (Ctrl+C, Ctrl+Z)</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Linux Process Control Signals:**
        
        **1. Ctrl+C (SIGINT - Signal 2)**
        - **What it does:** Sends interrupt signal to foreground process
        - **Command equivalent:** `kill -2 <PID>` or `kill -SIGINT <PID>`
        - **Behavior:** Gracefully terminates process, allows cleanup
        - **Example:** `sleep 100` then press Ctrl+C
        
        **2. Ctrl+Z (SIGTSTP - Signal 20)**
        - **What it does:** Suspends foreground process
        - **Command equivalent:** `kill -20 <PID>` or `kill -SIGTSTP <PID>`
        - **Behavior:** Stops process execution, keeps in memory
        - **Example:** `sleep 100` then press Ctrl+Z
        
        **3. Other Common Signals**
        ```bash
        # List all signals
        kill -l
        
        # Common signals
        SIGTERM (15): Graceful termination
        SIGKILL (9): Force kill (cannot be caught)
        SIGCONT (18): Resume suspended process
        SIGSTOP (19): Stop process (cannot be caught)
        ```
        
        **4. Managing Suspended Processes**
        ```bash
        # List jobs
        jobs
        
        # Resume suspended job
        fg %1          # Bring to foreground
        bg %1          # Run in background
        
        # Kill specific job
        kill %1
        ```
        
        **5. Signal Handling in Scripts**
        ```bash
        # Trap signals in bash script
        trap 'echo "Caught signal"; exit' SIGINT SIGTERM
        
        # Custom signal handler
        trap 'cleanup_function' EXIT
        ```
        
        **6. Process States**
        - **Running:** Process is executing
        - **Stopped:** Process suspended (Ctrl+Z)
        - **Zombie:** Process completed but not cleaned up
        - **Sleeping:** Process waiting for I/O or time
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Docker Operations Hub
elif selected == "🐳 Docker Operations Hub":
    st.markdown('<h2 class="cyber-header">🐳 Docker Operations Hub</h2>', unsafe_allow_html=True)
    
    docker_task = st.selectbox("Docker Operation:", [
        "List Containers", "Run Container", "Stop Container", "Remove Container",
        "Docker Case Study", "Run Tools in Docker", "Apache in Docker", "Systemctl in Docker",
        "GUI Software in Docker", "Sound Card Access", "Docker in Docker"
    ])
    
    if docker_task == "List Containers":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">Container Management</h3>', unsafe_allow_html=True)
        
        if st.button("📋 List Containers", key="list_containers_btn"):
            try:
                result = subprocess.run(['docker', 'ps', '-a'], capture_output=True, text=True)
                if result.returncode == 0:
                    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                    st.markdown("**Docker Containers:**")
                    st.code(result.stdout, language="bash")
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="error-message">❌ Error: {result.stderr}</div>', unsafe_allow_html=True)
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "Run Container":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">Run Container</h3>', unsafe_allow_html=True)
        
        image_name = st.text_input("Image Name:", placeholder="nginx:latest")
        container_name = st.text_input("Container Name:", placeholder="my-nginx")
        
        if st.button("🚀 Run Container", key="run_container_btn"):
            if image_name:
                try:
                    cmd = ['docker', 'run', '-d', '--name', container_name, image_name]
                    result = subprocess.run(cmd, capture_output=True, text=True)
                    if result.returncode == 0:
                        st.markdown('<div class="success-message">✅ Container started successfully!</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="error-message">❌ Error: {result.stderr}</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter an image name")
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "Docker Case Study":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📊 Docker Case Study - Why Companies Use Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Real-World Docker Use Cases and Benefits:**
        
        **1. Netflix - Microservices Architecture**
        - **Challenge:** Monolithic application handling 125M+ users
        - **Solution:** Docker containers for microservices
        - **Benefits:** 99.99% uptime, rapid deployment, cost savings
        
        **2. Uber - Ride-Sharing Platform**
        - **Challenge:** Scale to handle millions of rides globally
        - **Solution:** Docker containers for backend services
        - **Benefits:** Faster development cycles, consistent environments
        
        **3. Spotify - Music Streaming**
        - **Challenge:** Deploy 300+ microservices efficiently
        - **Solution:** Docker + Kubernetes orchestration
        - **Benefits:** Reduced deployment time from hours to minutes
        
        **4. PayPal - Financial Services**
        - **Challenge:** Legacy systems, slow deployment
        - **Solution:** Docker containers for new services
        - **Benefits:** 50% faster deployment, improved developer productivity
        
        **5. Airbnb - Accommodation Platform**
        - **Challenge:** Complex infrastructure management
        - **Solution:** Docker for consistent development environments
        - **Benefits:** Faster onboarding, reduced environment issues
        
        **Key Benefits Across Companies:**
        - **Consistency:** Same environment across development, testing, production
        - **Portability:** Run anywhere (cloud, on-premises, hybrid)
        - **Scalability:** Easy horizontal scaling with orchestration
        - **Security:** Isolated containers, reduced attack surface
        - **Cost Savings:** Better resource utilization, reduced infrastructure costs
        - **Developer Experience:** Faster development cycles, easier debugging
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "Run Tools in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🛠️ Run Tools and Technologies in Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Popular Tools to Run in Docker:**
        
        **1. Development Tools**
        ```bash
        # Python development environment
        docker run -it --rm -v $(pwd):/app python:3.9 bash
        cd /app && python --version
        
        # Node.js development
        docker run -it --rm -v $(pwd):/app node:16 bash
        cd /app && node --version
        
        # Go development
        docker run -it --rm -v $(pwd):/app golang:1.19 bash
        cd /app && go version
        ```
        
        **2. Database Tools**
        ```bash
        # MySQL
        docker run -d --name mysql-db -e MYSQL_ROOT_PASSWORD=password mysql:8.0
        
        # PostgreSQL
        docker run -d --name postgres-db -e POSTGRES_PASSWORD=password postgres:13
        
        # MongoDB
        docker run -d --name mongo-db -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=password mongo:5.0
        ```
        
        **3. Monitoring and Logging**
        ```bash
        # Prometheus
        docker run -d --name prometheus -p 9090:9090 prom/prometheus
        
        # Grafana
        docker run -d --name grafana -p 3000:3000 grafana/grafana
        
        # ELK Stack
        docker run -d --name elasticsearch -p 9200:9200 elasticsearch:7.17.0
        ```
        
        **4. Web Servers**
        ```bash
        # Nginx
        docker run -d --name nginx -p 80:80 nginx:latest
        
        # Apache
        docker run -d --name apache -p 80:80 httpd:2.4
        
        # Caddy
        docker run -d --name caddy -p 80:80 caddy:2
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "Apache in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🌐 Apache Web Server in Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Setup and Configure Apache in Docker:**
        
        **1. Basic Apache Container**
        ```bash
        # Run Apache container
        docker run -d --name apache-server -p 80:80 httpd:2.4
        
        # Check if running
        docker ps | grep apache
        ```
        
        **2. Custom Apache Configuration**
        ```bash
        # Create custom httpd.conf
        mkdir apache-config
        cat > apache-config/httpd.conf << 'EOF'
        ServerName localhost
        DocumentRoot /var/www/html
        <Directory /var/www/html>
            AllowOverride All
            Require all granted
        </Directory>
        EOF
        
        # Run with custom config
        docker run -d --name apache-custom \
          -p 80:80 \
          -v $(pwd)/apache-config/httpd.conf:/usr/local/apache2/conf/httpd.conf \
          httpd:2.4
        ```
        
        **3. Apache with Custom Content**
        ```bash
        # Create custom index.html
        mkdir apache-content
        echo "<h1>Hello from Docker Apache!</h1>" > apache-content/index.html
        
        # Run with custom content
        docker run -d --name apache-content \
          -p 80:80 \
          -v $(pwd)/apache-content:/var/www/html \
          httpd:2.4
        ```
        
        **4. Apache with SSL/TLS**
        ```bash
        # Generate self-signed certificate
        openssl req -x509 -nodes -days 365 -newkey rsa:2048 \
          -keyout apache-ssl/server.key -out apache-ssl/server.crt
        
        # Run with SSL
        docker run -d --name apache-ssl \
          -p 80:80 -p 443:443 \
          -v $(pwd)/apache-ssl:/etc/ssl/private \
          -v $(pwd)/apache-content:/var/www/html \
          httpd:2.4
        ```
        
        **5. Apache with PHP Support**
        ```bash
        # Run Apache with PHP
        docker run -d --name apache-php \
          -p 80:80 \
          -v $(pwd)/php-content:/var/www/html \
          php:8.0-apache
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "Systemctl in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">⚙️ Systemctl Command in Docker Containers</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Running Systemctl Inside Docker Containers:**
        
        **1. Why Systemctl Doesn't Work by Default**
        - Docker containers don't run systemd
        - Containers are designed to run single processes
        - Systemd requires PID 1 and full system access
        
        **2. Solutions to Enable Systemctl:**
        
        **Option A: Use systemd-enabled base images**
        ```bash
        # Use images with systemd support
        docker run -d --name systemd-container \
          --privileged \
          -v /sys/fs/cgroup:/sys/fs/cgroup:ro \
          centos/systemd:latest
        
        # Access the container
        docker exec -it systemd-container bash
        
        # Now systemctl works
        systemctl status
        systemctl start sshd
        ```
        
        **Option B: Use Docker with systemd**
        ```bash
        # Run container with systemd
        docker run -d --name systemd-ubuntu \
          --privileged \
          -v /sys/fs/cgroup:/sys/fs/cgroup:ro \
          ubuntu:20.04 /sbin/init
        
        # Install systemd
        docker exec -it systemd-ubuntu bash
        apt update && apt install -y systemd-sysv
        ```
        
        **Option C: Use Docker Compose with systemd**
        ```yaml
        version: '3.8'
        services:
          app:
            image: centos/systemd:latest
            privileged: true
            volumes:
              - /sys/fs/cgroup:/sys/fs/cgroup:ro
            command: /sbin/init
        ```
        
        **3. Alternative Approaches:**
        - Use process managers like supervisord
        - Use Docker's built-in restart policies
        - Use orchestration tools like Kubernetes
        - Use init systems like tini or dumb-init
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "GUI Software in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🖥️ Run Graphical Software in Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Running GUI Applications in Docker:**
        
        **1. X11 Forwarding Method**
        ```bash
        # Allow X11 connections
        xhost +local:docker
        
        # Run GUI app with X11 forwarding
        docker run -it --rm \
          -e DISPLAY=$DISPLAY \
          -v /tmp/.X11-unix:/tmp/.X11-unix \
          ubuntu:20.04 bash
        
        # Install and run GUI app
        apt update && apt install -y firefox
        firefox
        ```
        
        **2. VNC Server Method**
        ```bash
        # Run container with VNC
        docker run -d --name vnc-container \
          -p 5900:5900 \
          ubuntu:20.04 bash -c "
          apt update && apt install -y xvfb x11vnc openbox
          xvfb-run openbox-session &
          x11vnc -display :99 -nopw -listen localhost -xkb -ncache_cr -forever
          "
        
        # Connect with VNC client to localhost:5900
        ```
        
        **3. Using Xvfb (Virtual Display)**
        ```bash
        # Run container with virtual display
        docker run -it --rm \
          -e DISPLAY=:99 \
          ubuntu:20.04 bash -c "
          apt update && apt install -y xvfb firefox
          Xvfb :99 -screen 0 1024x768x24 &
          firefox
          "
        ```
        
        **4. Docker Compose for GUI Apps**
        ```yaml
        version: '3.8'
        services:
          firefox:
            image: ubuntu:20.04
            environment:
              - DISPLAY=${DISPLAY}
            volumes:
              - /tmp/.X11-unix:/tmp/.X11-unix
            command: >
              bash -c "apt update && apt install -y firefox && firefox"
        ```
        
        **5. Popular GUI Apps to Run:**
        - Firefox, Chrome browsers
        - GIMP, Inkscape graphics editors
        - LibreOffice office suite
        - VLC media player
        - Gedit, VSCode text editors
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "Sound Card Access":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔊 Sound Card Access in Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Enable Audio Output in Docker Containers:**
        
        **1. ALSA Audio Support**
        ```bash
        # Run container with ALSA access
        docker run -it --rm \
          --device /dev/snd \
          -e PULSE_SERVER=unix:${XDG_RUNTIME_DIR}/pulse/native \
          -v ${XDG_RUNTIME_DIR}/pulse/native:${XDG_RUNTIME_DIR}/pulse/native \
          -v ~/.config/pulse/cookie:/root/.config/pulse/cookie \
          ubuntu:20.04 bash
        
        # Install audio tools
        apt update && apt install -y alsa-utils pulseaudio
        ```
        
        **2. PulseAudio Integration**
        ```bash
        # Run with PulseAudio
        docker run -it --rm \
          -e PULSE_SERVER=unix:${XDG_RUNTIME_DIR}/pulse/native \
          -v ${XDG_RUNTIME_DIR}/pulse/native:${XDG_RUNTIME_DIR}/pulse/native \
          -v ~/.config/pulse/cookie:/root/.config/pulse/cookie \
          ubuntu:20.04 bash
        
        # Test audio
        apt update && apt install -y pulseaudio-utils
        paplay /usr/share/sounds/alsa/Front_Left.wav
        ```
        
        **3. Using Docker Compose for Audio**
        ```yaml
        version: '3.8'
        services:
          audio-app:
            image: ubuntu:20.04
            environment:
              - PULSE_SERVER=unix:${XDG_RUNTIME_DIR}/pulse/native
            volumes:
              - ${XDG_RUNTIME_DIR}/pulse/native:${XDG_RUNTIME_DIR}/pulse/native
              - ~/.config/pulse/cookie:/root/.config/pulse/cookie
            devices:
              - /dev/snd
        ```
        
        **4. Audio Applications to Test:**
        ```bash
        # Install and test various audio apps
        apt install -y mplayer vlc audacity
        
        # Play audio file
        mplayer /path/to/audio.mp3
        
        # Record audio
        arecord -d 5 test.wav
        ```
        
        **5. Troubleshooting Audio Issues:**
        - Check ALSA device: `aplay -l`
        - Check PulseAudio: `pactl list short sinks`
        - Verify device permissions: `ls -la /dev/snd/`
        - Check container capabilities: `docker run --cap-add=SYS_ADMIN`
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif docker_task == "Docker in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🐳 Docker Inside Docker (DinD)</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Setting Up Docker Inside Docker:**
        
        **1. Method 1: Docker Socket Mounting (Recommended)**
        ```bash
        # Run container with Docker socket access
        docker run -it --rm \
          -v /var/run/docker.sock:/var/run/docker.sock \
          -v $(pwd):/workspace \
          docker:latest bash
        
        # Inside container, Docker commands work
        docker ps
        docker run hello-world
        ```
        
        **2. Method 2: Full Docker in Docker**
        ```bash
        # Run DinD container
        docker run -it --rm \
          --privileged \
          --name dind \
          docker:dind
        
        # In another terminal, access the DinD container
        docker exec -it dind sh
        
        # Install Docker inside
        apk add --no-cache docker
        dockerd &
        ```
        
        **3. Using Docker Compose for DinD**
        ```yaml
        version: '3.8'
        services:
          dind:
            image: docker:dind
            privileged: true
            environment:
              DOCKER_TLS_CERTDIR: ""
            ports:
              - "2375:2375"
            volumes:
              - dind-storage:/var/lib/docker
          
          docker-client:
            image: docker:latest
            depends_on:
              - dind
            environment:
              DOCKER_HOST: tcp://dind:2375
            volumes:
              - /var/run/docker.sock:/var/run/docker.sock
        volumes:
          dind-storage:
        ```
        
        **4. Use Cases for DinD:**
        - CI/CD pipelines
        - Testing Docker builds
        - Docker development environments
        - Container orchestration testing
        
        **5. Security Considerations:**
        - DinD gives full access to host Docker daemon
        - Use read-only mounts when possible
        - Limit container capabilities
        - Consider using Docker socket mounting instead
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# AI Assistant Hub
elif selected == "🤖 AI Assistant Hub":
    st.markdown('<h2 class="cyber-header">🤖 AI Assistant Hub</h2>', unsafe_allow_html=True)
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-subheader">AI-Powered Automation</h3>', unsafe_allow_html=True)
    
    ai_task = st.selectbox("AI Task:", [
        "Text Generation", "Code Assistant", "Data Analysis", "Creative Writing"
    ])
    
    if ai_task == "Text Generation":
        prompt = st.text_area("Enter your prompt:", placeholder="Write a story about a futuristic city...")
        max_tokens = st.slider("Max Tokens:", 50, 1000, 200)
        
        if st.button("🚀 Generate with AI", key="ai_gen_btn"):
            if prompt:
                if not GEMINI_AVAILABLE:
                    st.error("❌ Gemini AI is not available. Please set the GEMINI_API_KEY environment variable.")
                else:
                    try:
                        response = model.generate_content(prompt)
                        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                        st.markdown("**AI Generated Content:**")
                        st.markdown(response.text)
                        st.markdown('</div>', unsafe_allow_html=True)
                    except Exception as e:
                        st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter a prompt")
    st.markdown('</div>', unsafe_allow_html=True)

# Machine Learning Lab
elif selected == "🚀 Machine Learning Lab":
    st.markdown('<h2 class="cyber-header">🚀 Machine Learning Lab</h2>', unsafe_allow_html=True)
    
    ml_task = st.selectbox("ML Task:", [
        "Data Visualization", "Model Training", "Prediction", "Model Evaluation", "Data Analysis",
        "Linear Regression in Docker", "Flask App in Docker", "Menu Python Project in Docker", "Firefox in Docker",
        "Data Imputation Techniques", "Categorical Variable Weights", "LLM Model Analysis", "Optimizer Use Cases", "Activation Functions"
    ])
    
    if ml_task == "Data Visualization":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📊 Data Visualization</h3>', unsafe_allow_html=True)
        
        st.info("Upload a CSV file to visualize data")
        uploaded_file = st.file_uploader("Choose CSV file", type=['csv'])
        
        if uploaded_file is not None:
            try:
                # Check for required ML dependencies
                try:
                    import pandas as pd
                    import plotly.express as px
                    import plotly.graph_objects as go
                except ImportError as e:
                    st.error(f"❌ Required ML libraries not available: {str(e)}")
                    st.info("Please install: pandas, plotly")
                    st.stop()
                
                # Read CSV data
                df = pd.read_csv(uploaded_file)
                
                st.markdown('<div class="success-message">✅ File uploaded successfully!</div>', unsafe_allow_html=True)
                st.markdown("**File Details:**")
                st.write(f"Filename: {uploaded_file.name}")
                st.write(f"File size: {uploaded_file.size} bytes")
                st.write(f"Rows: {len(df)}")
                st.write(f"Columns: {len(df.columns)}")
                
                # Show data preview
                st.markdown("**Data Preview:**")
                st.dataframe(df.head())
                
                # Column selection for visualization
                numeric_columns = df.select_dtypes(include=['number']).columns.tolist()
                if numeric_columns:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        x_col = st.selectbox("X-axis:", numeric_columns)
                    with col2:
                        y_col = st.selectbox("Y-axis:", numeric_columns)
                    
                    if x_col and y_col:
                        # Create scatter plot
                        fig = px.scatter(df, x=x_col, y=y_col, title=f"{x_col} vs {y_col}")
                        st.plotly_chart(fig, use_container_width=True)
                        
                        # Create histogram
                        fig2 = px.histogram(df, x=x_col, title=f"Distribution of {x_col}")
                        st.plotly_chart(fig2, use_container_width=True)
                else:
                    st.warning("No numeric columns found for visualization")
                    
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Model Training":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🤖 Model Training</h3>', unsafe_allow_html=True)
        
        st.info("Upload a CSV file for model training")
        train_file = st.file_uploader("Choose training data:", type=['csv'], key="train_file")
        
        if train_file is not None:
            try:
                # Check for required ML dependencies
                try:
                    import pandas as pd
                    from sklearn.model_selection import train_test_split
                    from sklearn.ensemble import RandomForestClassifier
                    from sklearn.metrics import accuracy_score, classification_report
                except ImportError as e:
                    st.error(f"❌ Required ML libraries not available: {str(e)}")
                    st.info("Please install: pandas, scikit-learn")
                    st.stop()
                
                # Load data
                df = pd.read_csv(train_file)
                
                st.markdown("**Data Loaded Successfully!**")
                st.write(f"Dataset shape: {df.shape}")
                
                # Select target column
                target_col = st.selectbox("Select Target Column:", df.columns.tolist())
                
                if target_col:
                    # Prepare features and target
                    X = df.drop(columns=[target_col])
                    y = df[target_col]
                    
                    # Handle categorical variables
                    X = pd.get_dummies(X)
                    
                    # Split data
                    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
                    
                    if st.button("🚀 Train Model", key="train_model_btn"):
                        # Train Random Forest
                        model = RandomForestClassifier(n_estimators=100, random_state=42)
                        model.fit(X_train, y_train)
                        
                        # Make predictions
                        y_pred = model.predict(X_test)
                        accuracy = accuracy_score(y_test, y_pred)
                        
                        st.markdown('<div class="success-message">✅ Model trained successfully!</div>', unsafe_allow_html=True)
                        st.write(f"**Accuracy:** {accuracy:.2%}")
                        
                        # Feature importance
                        feature_importance = pd.DataFrame({
                            'feature': X.columns,
                            'importance': model.feature_importances_
                        }).sort_values('importance', ascending=False)
                        
                        st.markdown("**Top Features:**")
                        st.dataframe(feature_importance.head(10))
                        
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Prediction":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔮 Prediction Engine</h3>', unsafe_allow_html=True)
        
        st.info("Make predictions using a trained model")
        
        # Simple prediction interface
        st.markdown("**Sample Prediction Interface:**")
        
        # Create sample input fields
        col1, col2 = st.columns(2)
        with col1:
            feature1 = st.number_input("Feature 1:", value=0.0)
            feature2 = st.number_input("Feature 2:", value=0.0)
        with col2:
            feature3 = st.number_input("Feature 3:", value=0.0)
            feature4 = st.number_input("Feature 4:", value=0.0)
        
        if st.button("🔮 Make Prediction", key="predict_btn"):
            # Simple prediction logic (demo)
            prediction = (feature1 + feature2 + feature3 + feature4) / 4
            
            st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
            st.markdown("**Prediction Result:**")
            st.write(f"**Predicted Value:** {prediction:.2f}")
            st.info("This is a demo prediction. Upload real data for actual predictions.")
            st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Model Evaluation":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📈 Model Evaluation</h3>', unsafe_allow_html=True)
        
        st.info("Evaluate model performance")
        
        # Sample evaluation metrics
        st.markdown("**Sample Evaluation Metrics:**")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Accuracy", "85.2%", "2.1%")
        with col2:
            st.metric("Precision", "0.87", "0.03")
        with col3:
            st.metric("Recall", "0.84", "0.02")
        with col4:
            st.metric("F1-Score", "0.85", "0.02")
        
        # Confusion matrix visualization
        st.markdown("**Confusion Matrix:**")
        try:
            import numpy as np
            
            # Sample confusion matrix
            cm = np.array([[45, 5], [8, 42]])
            
            # Create heatmap
            fig = go.Figure(data=go.Heatmap(
                z=cm,
                x=['Predicted 0', 'Predicted 1'],
                y=['Actual 0', 'Actual 1'],
                colorscale='Viridis'
            ))
            fig.update_layout(title="Confusion Matrix")
            st.plotly_chart(fig, use_container_width=True)
        except Exception as e:
            st.error(f"❌ Error creating confusion matrix: {str(e)}")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Data Analysis":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔍 Data Analysis</h3>', unsafe_allow_html=True)
        
        st.info("Upload a CSV file for comprehensive data analysis")
        analysis_file = st.file_uploader("Choose data file:", type=['csv'], key="analysis_file")
        
        if analysis_file is not None:
            try:
                # Check for required ML dependencies
                try:
                    import pandas as pd
                except ImportError as e:
                    st.error(f"❌ Required ML libraries not available: {str(e)}")
                    st.info("Please install: pandas")
                    st.stop()
                
                # Load data
                df = pd.read_csv(analysis_file)
                
                st.markdown("**Data Analysis Results:**")
                
                # Basic statistics
                st.markdown("**Basic Statistics:**")
                st.dataframe(df.describe())
                
                # Missing values
                st.markdown("**Missing Values:**")
                missing_data = df.isnull().sum()
                if missing_data.sum() > 0:
                    st.write(missing_data[missing_data > 0])
                else:
                    st.success("✅ No missing values found!")
                
                # Data types
                st.markdown("**Data Types:**")
                st.write(df.dtypes)
                
                # Unique values in categorical columns
                categorical_cols = df.select_dtypes(include=['object']).columns
                if len(categorical_cols) > 0:
                    st.markdown("**Categorical Columns:**")
                    for col in categorical_cols:
                        st.write(f"**{col}:** {df[col].nunique()} unique values")
                
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Linear Regression in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🐳 Linear Regression Model in Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Run Linear Regression Inside Docker Container:**
        
        **1. Dockerfile for ML Environment:**
        ```dockerfile
        FROM python:3.9-slim
        
        WORKDIR /app
        
        # Install required packages
        COPY requirements.txt .
        RUN pip install -r requirements.txt
        
        # Copy application code
        COPY . .
        
        CMD ["python", "linear_regression.py"]
        ```
        
        **2. Requirements.txt:**
        ```txt
        numpy==1.21.0
        pandas==1.3.0
        scikit-learn==1.0.0
        matplotlib==3.4.0
        seaborn==0.11.0
        ```
        
        **3. Linear Regression Script:**
        ```python
        import numpy as np
        import pandas as pd
        from sklearn.linear_model import LinearRegression
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import mean_squared_error, r2_score
        import matplotlib.pyplot as plt
        
        def create_sample_data():
            # Generate sample data
            np.random.seed(42)
            X = np.random.rand(100, 1) * 10
            y = 2 * X + 1 + np.random.randn(100, 1) * 0.5
            return X, y
        
        def train_linear_regression():
            # Create data
            X, y = create_sample_data()
            
            # Split data
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
            
            # Train model
            model = LinearRegression()
            model.fit(X_train, y_train)
            
            # Make predictions
            y_pred = model.predict(X_test)
            
            # Calculate metrics
            mse = mean_squared_error(y_test, y_pred)
            r2 = r2_score(y_test, y_pred)
            
            print(f"Model Coefficients: {model.coef_[0][0]:.4f}")
            print(f"Intercept: {model.intercept_[0]:.4f}")
            print(f"Mean Squared Error: {mse:.4f}")
            print(f"R² Score: {r2:.4f}")
            
            # Plot results
            plt.figure(figsize=(10, 6))
            plt.scatter(X_test, y_test, color='blue', label='Actual')
            plt.plot(X_test, y_pred, color='red', label='Predicted')
            plt.xlabel('X')
            plt.ylabel('y')
            plt.title('Linear Regression Results')
            plt.legend()
            plt.savefig('regression_results.png')
            plt.show()
            
            return model
        
        if __name__ == "__main__":
            model = train_linear_regression()
        ```
        
        **4. Docker Commands:**
        ```bash
        # Build image
        docker build -t ml-linear-regression .
        
        # Run container
        docker run -it --rm ml-linear-regression
        
        # Run with volume mount for data
        docker run -it --rm -v $(pwd)/data:/app/data ml-linear-regression
        ```
        
        **5. Docker Compose:**
        ```yaml
        version: '3.8'
        services:
          ml-app:
            build: .
            volumes:
              - ./data:/app/data
              - ./results:/app/results
            environment:
              - PYTHONUNBUFFERED=1
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Flask App in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🌐 Flask App Inside Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Deploy Flask Application in Docker:**
        
        **1. Flask Application:**
        ```python
        from flask import Flask, request, jsonify
        import numpy as np
        from sklearn.linear_model import LinearRegression
        import pickle
        import os
        
        app = Flask(__name__)
        
        # Load pre-trained model
        model_path = 'model.pkl'
        if os.path.exists(model_path):
            with open(model_path, 'rb') as f:
                model = pickle.load(f)
        else:
            # Train a simple model if none exists
            X = np.random.rand(100, 1) * 10
            y = 2 * X + 1 + np.random.randn(100, 1) * 0.5
            model = LinearRegression()
            model.fit(X, y)
            
            # Save model
            with open(model_path, 'wb') as f:
                pickle.dump(model, f)
        
        @app.route('/')
        def home():
            return '''
            <h1>ML Prediction API</h1>
            <p>Send POST request to /predict with JSON data</p>
            <p>Example: {"features": [5.0]}</p>
            '''
        
        @app.route('/predict', methods=['POST'])
        def predict():
            try:
                data = request.get_json()
                features = np.array(data['features']).reshape(1, -1)
                prediction = model.predict(features)[0]
                
                return jsonify({
                    'prediction': float(prediction),
                    'features': data['features']
                })
            except Exception as e:
                return jsonify({'error': str(e)}), 400
        
        @app.route('/health')
        def health():
            return jsonify({'status': 'healthy'})
        
        if __name__ == '__main__':
            app.run(host='0.0.0.0', port=5000, debug=False)
        ```
        
        **2. Dockerfile:**
        ```dockerfile
        FROM python:3.9-slim
        
        WORKDIR /app
        
        # Install system dependencies
        RUN apt-get update && apt-get install -y \
            gcc \
            && rm -rf /var/lib/apt/lists/*
        
        # Copy requirements and install Python packages
        COPY requirements.txt .
        RUN pip install -r requirements.txt
        
        # Copy application
        COPY . .
        
        # Expose port
        EXPOSE 5000
        
        # Run application
        CMD ["python", "app.py"]
        ```
        
        **3. Requirements.txt:**
        ```txt
        flask==2.0.1
        numpy==1.21.0
        scikit-learn==1.0.0
        gunicorn==20.1.0
        ```
        
        **4. Docker Commands:**
        ```bash
        # Build image
        docker build -t flask-ml-app .
        
        # Run container
        docker run -d -p 5000:5000 --name ml-api flask-ml-app
        
        # Test API
        curl http://localhost:5000/
        curl -X POST http://localhost:5000/predict \
          -H "Content-Type: application/json" \
          -d '{"features": [5.0]}'
        ```
        
        **5. Docker Compose with Multiple Services:**
        ```yaml
        version: '3.8'
        services:
          ml-api:
            build: .
            ports:
              - "5000:5000"
            environment:
              - FLASK_ENV=production
            volumes:
              - ./models:/app/models
            restart: unless-stopped
          
          nginx:
            image: nginx:alpine
            ports:
              - "80:80"
            volumes:
              - ./nginx.conf:/etc/nginx/nginx.conf
            depends_on:
              - ml-api
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Menu Python Project in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📋 Menu-Based Python Project in Docker</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **CLI Menu Project Containerized:**
        
        **1. Menu Application:**
        ```python
        import os
        import sys
        import time
        
        class MenuApp:
            def __init__(self):
                self.running = True
                self.menu_options = {
                    '1': ('System Information', self.show_system_info),
                    '2': ('File Operations', self.file_operations),
                    '3': ('Network Tools', self.network_tools),
                    '4': ('Data Analysis', self.data_analysis),
                    '5': ('Exit', self.exit_app)
                }
            
            def display_menu(self):
                os.system('clear' if os.name == 'posix' else 'cls')
                print("=" * 50)
                print("           PYTHON MENU APPLICATION")
                print("=" * 50)
                
                for key, (description, _) in self.menu_options.items():
                    print(f"{key}. {description}")
                
                print("=" * 50)
            
            def show_system_info(self):
                print("\n--- System Information ---")
                print(f"Python Version: {sys.version}")
                print(f"Platform: {sys.platform}")
                print(f"Current Directory: {os.getcwd()}")
                input("\nPress Enter to continue...")
            
            def file_operations(self):
                while True:
                    print("\n--- File Operations ---")
                    print("1. List files")
                    print("2. Create file")
                    print("3. Read file")
                    print("4. Back to main menu")
                    
                    choice = input("Select option: ")
                    
                    if choice == '1':
                        files = os.listdir('.')
                        for file in files:
                            print(f"- {file}")
                    elif choice == '2':
                        filename = input("Enter filename: ")
                        content = input("Enter content: ")
                        with open(filename, 'w') as f:
                            f.write(content)
                        print(f"File {filename} created!")
                    elif choice == '3':
                        filename = input("Enter filename: ")
                        try:
                            with open(filename, 'r') as f:
                                print(f.read())
                        except FileNotFoundError:
                            print("File not found!")
                    elif choice == '4':
                        break
                    
                    input("\nPress Enter to continue...")
            
            def network_tools(self):
                print("\n--- Network Tools ---")
                try:
                    import requests
                    response = requests.get('https://httpbin.org/ip')
                    print(f"Your IP: {response.json()['origin']}")
                except ImportError:
                    print("Requests library not available")
                input("\nPress Enter to continue...")
            
            def data_analysis(self):
                print("\n--- Data Analysis ---")
                try:
                    import numpy as np
                    data = np.random.rand(10)
                    print(f"Random data: {data}")
                    print(f"Mean: {np.mean(data):.4f}")
                    print(f"Std: {np.std(data):.4f}")
                except ImportError:
                    print("NumPy not available")
                input("\nPress Enter to continue...")
            
            def exit_app(self):
                print("\nGoodbye!")
                self.running = False
            
            def run(self):
                while self.running:
                    self.display_menu()
                    choice = input("Select option: ")
                    
                    if choice in self.menu_options:
                        _, func = self.menu_options[choice]
                        func()
                    else:
                        print("Invalid option!")
                        time.sleep(1)
        
        if __name__ == "__main__":
            app = MenuApp()
            app.run()
        ```
        
        **2. Dockerfile:**
        ```dockerfile
        FROM python:3.9-slim
        
        WORKDIR /app
        
        # Install system tools
        RUN apt-get update && apt-get install -y \
            curl \
            wget \
            vim \
            && rm -rf /var/lib/apt/lists/*
        
        # Copy requirements
        COPY requirements.txt .
        RUN pip install -r requirements.txt
        
        # Copy application
        COPY . .
        
        # Make executable
        RUN chmod +x menu_app.py
        
        # Run in interactive mode
        CMD ["python", "menu_app.py"]
        ```
        
        **3. Requirements.txt:**
        ```txt
        requests==2.26.0
        numpy==1.21.0
        pandas==1.3.0
        ```
        
        **4. Docker Commands:**
        ```bash
        # Build image
        docker build -t menu-python-app .
        
        # Run interactively
        docker run -it --rm menu-python-app
        
        # Run with volume mount
        docker run -it --rm -v $(pwd):/app/data menu-python-app
        ```
        
        **5. Docker Compose:**
        ```yaml
        version: '3.8'
        services:
          menu-app:
            build: .
            stdin_open: true
            tty: true
            volumes:
              - ./data:/app/data
              - ./logs:/app/logs
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Firefox in Docker":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🦊 Firefox Browser in Docker with GUI</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Install Firefox in Docker Container:**
        
        **1. Dockerfile with Firefox:**
        ```dockerfile
        FROM ubuntu:20.04
        
        # Set environment variables
        ENV DEBIAN_FRONTEND=noninteractive
        ENV DISPLAY=:99
        
        # Install system dependencies
        RUN apt-get update && apt-get install -y \
            firefox \
            xvfb \
            x11vnc \
            openbox \
            xterm \
            && rm -rf /var/lib/apt/lists/*
        
        # Create user
        RUN useradd -m -s /bin/bash firefox_user
        USER firefox_user
        WORKDIR /home/firefox_user
        
        # Expose VNC port
        EXPOSE 5900
        
        # Start VNC server and Firefox
        CMD ["sh", "-c", "Xvfb :99 -screen 0 1024x768x24 & openbox-session & x11vnc -display :99 -nopw -listen localhost -xkb -ncache_cr -forever & firefox"]
        ```
        
        **2. Alternative with X11 Forwarding:**
        ```dockerfile
        FROM ubuntu:20.04
        
        # Install Firefox and dependencies
        RUN apt-get update && apt-get install -y \
            firefox \
            dbus-x11 \
            && rm -rf /var/lib/apt/lists/*
        
        # Create user
        RUN useradd -m -s /bin/bash firefox_user
        USER firefox_user
        WORKDIR /home/firefox_user
        
        # Start Firefox
        CMD ["firefox"]
        ```
        
        **3. Docker Run Commands:**
        ```bash
        # Method 1: VNC Server
        docker run -d --name firefox-vnc \
          -p 5900:5900 \
          firefox-docker
        
        # Connect with VNC client to localhost:5900
        
        # Method 2: X11 Forwarding
        xhost +local:docker
        docker run -it --rm \
          -e DISPLAY=$DISPLAY \
          -v /tmp/.X11-unix:/tmp/.X11-unix \
          firefox-docker
        ```
        
        **4. Docker Compose:**
        ```yaml
        version: '3.8'
        services:
          firefox:
            build: .
            ports:
              - "5900:5900"
            environment:
              - DISPLAY=:99
            volumes:
              - firefox-data:/home/firefox_user/.mozilla
            restart: unless-stopped
          
          vnc-client:
            image: dperson/vnc
            ports:
              - "8080:8080"
            environment:
              - VNC_PASSWORD=password
            depends_on:
              - firefox
        
        volumes:
          firefox-data:
        ```
        
        **5. Usage Examples:**
        ```bash
        # Build and run
        docker build -t firefox-gui .
        docker run -d -p 5900:5900 firefox-gui
        
        # Access via VNC
        # Use VNC client to connect to localhost:5900
        
        # Run with custom Firefox profile
        docker run -d -p 5900:5900 \
          -v ~/.mozilla:/home/firefox_user/.mozilla \
          firefox-gui
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Data Imputation Techniques":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔍 Data Imputation Techniques</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Comprehensive Data Imputation Methods:**
        
        **1. Statistical Imputation:**
        ```python
        import pandas as pd
        import numpy as np
        from sklearn.impute import SimpleImputer
        
        def statistical_imputation(df):
            # Mean imputation for numeric columns
            numeric_imputer = SimpleImputer(strategy='mean')
            df_numeric = df.select_dtypes(include=[np.number])
            df_numeric_imputed = pd.DataFrame(
                numeric_imputer.fit_transform(df_numeric),
                columns=df_numeric.columns,
                index=df_numeric.index
            )
            
            # Mode imputation for categorical columns
            categorical_imputer = SimpleImputer(strategy='most_frequent')
            df_categorical = df.select_dtypes(include=['object'])
            df_categorical_imputed = pd.DataFrame(
                categorical_imputer.fit_transform(df_categorical),
                columns=df_categorical.columns,
                index=df_categorical.index
            )
            
            # Combine results
            df_imputed = pd.concat([df_numeric_imputed, df_categorical_imputed], axis=1)
            return df_imputed
        
        # Usage
        df = pd.DataFrame({
            'A': [1, 2, np.nan, 4],
            'B': ['a', 'b', np.nan, 'd'],
            'C': [1.1, 2.2, np.nan, 4.4]
        })
        
        df_imputed = statistical_imputation(df)
        print(df_imputed)
        ```
        
        **2. K-Nearest Neighbors Imputation:**
        ```python
        from sklearn.impute import KNNImputer
        
        def knn_imputation(df, n_neighbors=5):
            # KNN imputation works only with numeric data
            df_numeric = df.select_dtypes(include=[np.number])
            
            imputer = KNNImputer(n_neighbors=n_neighbors)
            df_imputed = pd.DataFrame(
                imputer.fit_transform(df_numeric),
                columns=df_numeric.columns,
                index=df_numeric.index
            )
            
            return df_imputed
        
        # Usage
        df_imputed_knn = knn_imputation(df)
        print(df_imputed_knn)
        ```
        
        **3. Iterative Imputation (MICE):**
        ```python
        from sklearn.experimental import enable_iterative_imputer
        from sklearn.impute import IterativeImputer
        
        def iterative_imputation(df):
            # Iterative imputation for numeric columns
            df_numeric = df.select_dtypes(include=[np.number])
            
            imputer = IterativeImputer(
                max_iter=10,
                random_state=42,
                skip_complete=True
            )
            
            df_imputed = pd.DataFrame(
                imputer.fit_transform(df_numeric),
                columns=df_numeric.columns,
                index=df_numeric.index
            )
            
            return df_imputed
        
        # Usage
        df_imputed_iterative = iterative_imputation(df)
        print(df_imputed_iterative)
        ```
        
        **4. Advanced Imputation Techniques:**
        ```python
        def advanced_imputation(df):
            # Multiple imputation strategies
            strategies = {
                'mean': SimpleImputer(strategy='mean'),
                'median': SimpleImputer(strategy='median'),
                'constant': SimpleImputer(strategy='constant', fill_value=0),
                'knn': KNNImputer(n_neighbors=3),
                'iterative': IterativeImputer(random_state=42)
            }
            
            results = {}
            df_numeric = df.select_dtypes(include=[np.number])
            
            for name, imputer in strategies.items():
                try:
                    df_imputed = pd.DataFrame(
                        imputer.fit_transform(df_numeric),
                        columns=df_numeric.columns,
                        index=df_numeric.index
                    )
                    results[name] = df_imputed
                except Exception as e:
                    print(f"Error with {name}: {e}")
            
            return results
        
        # Usage
        imputation_results = advanced_imputation(df)
        for method, result in imputation_results.items():
            print(f"\n{method.upper()} Imputation:")
            print(result)
        ```
        
        **5. Custom Imputation Functions:**
        ```python
        def custom_imputation(df, method='interpolate'):
            if method == 'interpolate':
                # Forward fill then backward fill
                df_imputed = df.fillna(method='ffill').fillna(method='bfill')
            elif method == 'rolling_mean':
                # Rolling mean imputation
                df_imputed = df.fillna(df.rolling(window=3, min_periods=1).mean())
            elif method == 'regression':
                # Regression-based imputation
                df_imputed = df.copy()
                for col in df.columns:
                    if df[col].isnull().sum() > 0:
                        # Use other columns to predict missing values
                        other_cols = df.columns[df.columns != col]
                        X = df[other_cols].dropna()
                        y = df[col].dropna()
                        
                        if len(X) > 0 and len(y) > 0:
                            try:
                                from sklearn.linear_model import LinearRegression
                                model = LinearRegression()
                                model.fit(X, y)
                                
                                # Predict missing values
                                missing_mask = df[col].isnull()
                                if missing_mask.sum() > 0:
                                    X_missing = df[other_cols][missing_mask]
                                    predictions = model.predict(X_missing)
                                    df_imputed.loc[missing_mask, col] = predictions
                            except:
                                pass
            
            return df_imputed
        
        # Usage
        df_imputed_custom = custom_imputation(df, method='interpolate')
        print(df_imputed_custom)
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif ml_task == "Categorical Variable Weights":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">⚖️ Categorical Variable Weight Analysis</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Understanding Categorical Variable Weights:**
        
        **1. Weight of Evidence (WoE) and Information Value (IV):**
        ```python
        import pandas as pd
        import numpy as np
        from scipy import stats
        
        def calculate_woe_iv(df, categorical_col, target_col):
            """
            Calculate Weight of Evidence and Information Value for categorical variables
            """
            # Create contingency table
            contingency = pd.crosstab(df[categorical_col], df[target_col])
            
            # Calculate percentages
            total_positive = df[target_col].sum()
            total_negative = len(df) - total_positive
            
            # Calculate WoE and IV for each category
            woe_dict = {}
            iv_total = 0
            
            for category in df[categorical_col].unique():
                if category in contingency.index:
                    positive = contingency.loc[category, 1] if 1 in contingency.columns else 0
                    negative = contingency.loc[category, 0] if 0 in contingency.columns else 0
                    
                    # Avoid division by zero
                    if positive == 0 or negative == 0:
                        woe = 0
                    else:
                        # Calculate WoE
                        positive_pct = positive / total_positive
                        negative_pct = negative / total_negative
                        woe = np.log(positive_pct / negative_pct)
                    
                    # Calculate IV contribution
                    iv_contribution = (positive_pct - negative_pct) * woe
                    iv_total += abs(iv_contribution)
                    
                    woe_dict[category] = {
                        'woe': woe,
                        'positive': positive,
                        'negative': negative,
                        'iv_contribution': iv_contribution
                    }
            
            return woe_dict, iv_total
        
        # Example usage
        df = pd.DataFrame({
            'category': ['A', 'A', 'B', 'B', 'C', 'C', 'A', 'B'],
            'target': [1, 1, 0, 0, 1, 0, 1, 0]
        })
        
        woe_results, iv_total = calculate_woe_iv(df, 'category', 'target')
        print(f"Information Value: {iv_total:.4f}")
        for category, result in woe_results.items():
            print(f"{category}: WoE = {result['woe']:.4f}, IV = {result['iv_contribution']:.4f}")
        ```
        
        **2. Chi-Square Test for Independence:**
        ```python
        def chi_square_test(df, categorical_col, target_col):
            """
            Perform Chi-Square test to check independence between categorical variables
            """
            # Create contingency table
            contingency = pd.crosstab(df[categorical_col], df[target_col])
            
            # Perform Chi-Square test
            chi2, p_value, dof, expected = stats.chi2_contingency(contingency)
            
            # Calculate Cramer's V (effect size)
            n = len(df)
            min_dim = min(contingency.shape) - 1
            cramer_v = np.sqrt(chi2 / (n * min_dim))
            
            return {
                'chi2': chi2,
                'p_value': p_value,
                'dof': dof,
                'cramer_v': cramer_v,
                'contingency_table': contingency
            }
        
        # Usage
        chi2_results = chi_square_test(df, 'category', 'target')
        print(f"Chi-Square: {chi2_results['chi2']:.4f}")
        print(f"P-value: {chi2_results['p_value']:.4f}")
        print(f"Cramer's V: {chi2_results['cramer_v']:.4f}")
        ```
        
        **3. Mutual Information:**
        ```python
        from sklearn.feature_selection import mutual_info_classif
        
        def mutual_information_analysis(df, categorical_col, target_col):
            """
            Calculate mutual information between categorical variables and target
            """
            # Convert categorical to numeric for mutual info calculation
            df_encoded = df.copy()
            df_encoded[categorical_col] = pd.Categorical(df_encoded[categorical_col]).codes
            
            # Calculate mutual information
            mi_scores = mutual_info_classif(
                df_encoded[[categorical_col]], 
                df_encoded[target_col],
                random_state=42
            )
            
            return {
                'mutual_info_score': mi_scores[0],
                'categorical_column': categorical_col,
                'target_column': target_col
            }
        
        # Usage
        mi_results = mutual_information_analysis(df, 'category', 'target')
        print(f"Mutual Information Score: {mi_results['mutual_info_score']:.4f}")
        ```
        
        **4. Weight Stability Analysis:**
        ```python
        def weight_stability_analysis(df, categorical_col, target_col, n_bootstrap=100):
            """
            Analyze stability of weights across bootstrap samples
            """
            import numpy as np
            
            woe_values = []
            iv_values = []
            
            for _ in range(n_bootstrap):
                # Bootstrap sample
                bootstrap_idx = np.random.choice(len(df), size=len(df), replace=True)
                df_bootstrap = df.iloc[bootstrap_idx]
                
                # Calculate WoE and IV for bootstrap sample
                woe_dict, iv_total = calculate_woe_iv(df_bootstrap, categorical_col, target_col)
                
                # Store results
                woe_values.append(list(woe_dict.values())[0]['woe'] if woe_dict else 0)
                iv_values.append(iv_total)
            
            # Calculate stability metrics
            woe_mean, woe_std = np.mean(woe_values), np.std(woe_values)
            iv_mean, iv_std = np.mean(iv_values), np.std(iv_values)
            
            # Coefficient of variation
            woe_cv = woe_std / abs(woe_mean) if woe_mean != 0 else 0
            iv_cv = iv_std / abs(iv_mean) if iv_mean != 0 else 0
            
            return {
                'woe_mean': woe_mean,
                'woe_std': woe_std,
                'woe_cv': woe_cv,
                'iv_mean': iv_mean,
                'iv_std': iv_std,
                'iv_cv': iv_cv
            }
        
        # Usage
        stability_results = weight_stability_analysis(df, 'category', 'target')
        for category, stats in stability_results.items():
            print(f"\nCategory '{category}' stability:")
            print(f"  WoE mean ± std: {stats['woe_mean']:.4f} ± {stats['woe_std']:.4f}")
            print(f"  WoE CV: {stats['woe_cv']:.4f}")
            print(f"  IV mean ± std: {stats['iv_mean']:.4f} ± {stats['iv_std']:.4f}")
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
        ```python
        from sklearn.feature_selection import mutual_info_classif
        
        def mutual_information_analysis(df, categorical_col, target_col):
            """
            Calculate mutual information between categorical variable and target
            """
            # Encode categorical variable
            from sklearn.preprocessing import LabelEncoder
            le = LabelEncoder()
            encoded_cat = le.fit_transform(df[categorical_col])
            
            # Calculate mutual information
            mi_score = mutual_info_classif(
                encoded_cat.reshape(-1, 1), 
                df[target_col],
                random_state=42
            )[0]
            
            return mi_score
        
        # Usage
        mi_score = mutual_information_analysis(df, 'category', 'target')
        print(f"Mutual Information: {mi_score:.4f}")
        ```
        
        **4. Feature Importance Analysis:**
        ```python
        from sklearn.ensemble import RandomForestClassifier
        
        def feature_importance_analysis(df, categorical_col, target_col):
            """
            Analyze feature importance using Random Forest
            """
            # One-hot encode categorical variable
            df_encoded = pd.get_dummies(df, columns=[categorical_col])
            
            # Prepare features and target
            X = df_encoded.drop(columns=[target_col])
            y = df_encoded[target_col]
            
            # Train Random Forest
            rf = RandomForestClassifier(n_estimators=100, random_state=42)
            rf.fit(X, y)
            
            # Get feature importance
            feature_importance = pd.DataFrame({
                'feature': X.columns,
                'importance': rf.feature_importances_
            }).sort_values('importance', ascending=False)
            
            return feature_importance
        
        # Usage
        importance_df = feature_importance_analysis(df, 'category', 'target')
        print("Feature Importance:")
        print(importance_df)
        ```
        
        **5. Weight Analysis After Dropping Categories:**
        ```python
        def analyze_dropped_category_weights(df, categorical_col, target_col):
            """
            Analyze how weights change when categories are dropped
            """
            original_woe, original_iv = calculate_woe_iv(df, categorical_col, target_col)
            
            results = {}
            categories = df[categorical_col].unique()
            
            for category_to_drop in categories:
                # Create subset without the category
                df_subset = df[df[categorical_col] != category_to_drop].copy()
                
                if len(df_subset) > 0:
                    # Calculate WoE and IV for subset
                    subset_woe, subset_iv = calculate_woe_iv(df_subset, categorical_col, target_col)
                    
                    # Calculate weight changes
                    weight_changes = {}
                    for cat in subset_woe:
                        if cat in original_woe:
                            woe_change = subset_woe[cat]['woe'] - original_woe[cat]['woe']
                            weight_changes[cat] = woe_change
                    
                    results[category_to_drop] = {
                        'subset_iv': subset_iv,
                        'iv_change': subset_iv - original_iv,
                        'weight_changes': weight_changes,
                        'remaining_categories': len(subset_woe)
                    }
            
            return results
        
        # Usage
        dropped_analysis = analyze_dropped_category_weights(df, 'category', 'target')
        for dropped_cat, analysis in dropped_analysis.items():
            print(f"\nDropping category '{dropped_cat}':")
            print(f"  IV change: {analysis['iv_change']:.4f}")
            print(f"  Remaining categories: {analysis['remaining_categories']}")
            print(f"  Weight changes: {analysis['weight_changes']}")
        ```
        
        **6. Weight Stability Analysis:**
        ```python
        def weight_stability_analysis(df, categorical_col, target_col, n_splits=5):
            """
            Analyze weight stability across different data splits
            """
            from sklearn.model_selection import StratifiedKFold
            
            skf = StratifiedKFold(n_splits=n_splits, shuffle=True, random_state=42)
            
            stability_results = {}
            categories = df[categorical_col].unique()
            
            for category in categories:
                woe_values = []
                iv_values = []
                
                for train_idx, test_idx in skf.split(df, df[target_col]):
                    df_train = df.iloc[train_idx]
                    df_test = df.iloc[test_idx]
                    
                    # Calculate WoE on training set
                    train_woe, train_iv = calculate_woe_iv(df_train, categorical_col, target_col)
                    
                    if category in train_woe:
                        woe_values.append(train_woe[category]['woe'])
                        iv_values.append(train_iv)
                
                if woe_values:
                    stability_results[category] = {
                        'woe_mean': np.mean(woe_values),
                        'woe_std': np.std(woe_values),
                        'woe_cv': np.std(woe_values) / np.mean(woe_values) if np.mean(woe_values) != 0 else 0,
                        'iv_mean': np.mean(iv_values),
                        'iv_std': np.std(iv_values)
                    }
            
            return stability_results
        
        # Usage
        stability_results = weight_stability_analysis(df, 'category', 'target')
        for category, stats in stability_results.items():
            print(f"\nCategory '{category}' stability:")
            print(f"  WoE mean ± std: {stats['woe_mean']:.4f} ± {stats['woe_std']:.4f}")
            print(f"  WoE CV: {stats['woe_cv']:.4f}")
            print(f"  IV mean ± std: {stats['iv_mean']:.4f} ± {stats['iv_std']:.4f}")
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Windows Automation Suite
elif selected == "🪟 Windows Automation Suite":
    st.markdown('<h2 class="cyber-header">🪟 Windows Automation Suite</h2>', unsafe_allow_html=True)
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-subheader">Windows System Automation</h3>', unsafe_allow_html=True)
    
    win_task = st.selectbox("Windows Task:", [
        "System Information", "Process Management", "File Operations", "Registry Editor"
    ])
    
    if win_task == "System Information":
        if st.button("📊 Get System Info", key="sysinfo_btn"):
            try:
                import platform
                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                st.markdown("**System Information:**")
                st.write(f"OS: {platform.system()} {platform.release()}")
                st.write(f"Architecture: {platform.machine()}")
                st.write(f"Processor: {platform.processor()}")
                st.write(f"Python Version: {platform.python_version()}")
                st.markdown('</div>', unsafe_allow_html=True)
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# AI-Powered File Nexus
elif selected == "🗂️ AI-Powered File Nexus":
    st.markdown('<h2 class="cyber-header">🗂️ AI-Powered File Nexus</h2>', unsafe_allow_html=True)
    
    file_task = st.selectbox("File Operation:", [
        "File Upload & Analysis", "Text Extraction", "Image Processing", "Document Summary", "File Converter"
    ])
    
    if file_task == "File Upload & Analysis":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📁 File Upload & Analysis</h3>', unsafe_allow_html=True)
        
        uploaded_file = st.file_uploader("Choose a file", type=['txt', 'pdf', 'jpg', 'png', 'docx', 'csv', 'json'])
        
        if uploaded_file is not None:
            st.markdown('<div class="success-message">✅ File uploaded successfully!</div>', unsafe_allow_html=True)
            st.write(f"**File:** {uploaded_file.name}")
            st.write(f"**Size:** {uploaded_file.size} bytes")
            st.write(f"**Type:** {uploaded_file.type}")
            
            # File analysis based on type
            if uploaded_file.type == "text/plain":
                content = uploaded_file.read().decode()
                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                st.markdown("**File Content:**")
                st.text(content[:1000] + "..." if len(content) > 1000 else content)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # Text analysis
                word_count = len(content.split())
                char_count = len(content)
                line_count = len(content.splitlines())
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Words", word_count)
                with col2:
                    st.metric("Characters", char_count)
                with col3:
                    st.metric("Lines", line_count)
            
            elif uploaded_file.type == "application/pdf":
                try:
                    # Check for PyPDF2
                    try:
                        import PyPDF2
                    except ImportError:
                        st.error("❌ PyPDF2 is not available. Please install PyPDF2 for PDF processing.")
                        st.stop()
                    
                    pdf_reader = PyPDF2.PdfReader(uploaded_file)
                    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                    st.markdown("**PDF Analysis:**")
                    st.write(f"**Pages:** {len(pdf_reader.pages)}")
                    
                    # Extract text from first page
                    page = pdf_reader.pages[0]
                    text = page.extract_text()
                    st.write("**First Page Content:**")
                    st.text(text[:500] + "..." if len(text) > 500 else text)
                    st.markdown('</div>', unsafe_allow_html=True)
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error reading PDF: {str(e)}</div>', unsafe_allow_html=True)
            
            elif uploaded_file.type in ["image/jpeg", "image/png"]:
                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                st.markdown("**Image Analysis:**")
                st.image(uploaded_file, caption=uploaded_file.name, use_column_width=True)
                
                # Basic image info
                try:
                    from PIL import Image
                    img = Image.open(uploaded_file)
                except ImportError:
                    st.error("❌ PIL/Pillow is not available. Please install Pillow for image processing.")
                    st.stop()
                st.write(f"**Dimensions:** {img.size[0]} x {img.size[1]} pixels")
                st.write(f"**Mode:** {img.mode}")
                st.write(f"**Format:** {img.format}")
                st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif file_task == "Text Extraction":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📝 Text Extraction</h3>', unsafe_allow_html=True)
        
        st.info("Upload a file to extract text content")
        extract_file = st.file_uploader("Choose file for text extraction:", type=['pdf', 'jpg', 'png'], key="extract_file")
        
        if extract_file is not None:
            try:
                if extract_file.type == "application/pdf":
                    try:
                        import PyPDF2
                        pdf_reader = PyPDF2.PdfReader(extract_file)
                    except ImportError:
                        st.error("❌ PyPDF2 is not available. Please install PyPDF2 for PDF processing.")
                        st.stop()
                    extracted_text = ""
                    
                    for page_num, page in enumerate(pdf_reader.pages):
                        extracted_text += f"\n--- Page {page_num + 1} ---\n"
                        extracted_text += page.extract_text()
                    
                    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                    st.markdown("**Extracted Text:**")
                    st.text(extracted_text[:2000] + "..." if len(extracted_text) > 2000 else extracted_text)
                    st.markdown('</div>', unsafe_allow_html=True)
                
                elif extract_file.type in ["image/jpeg", "image/png"]:
                    st.info("Image text extraction requires OCR. This is a demo.")
                    st.markdown('<div class="success-message">✅ Image uploaded for text extraction!</div>', unsafe_allow_html=True)
                    
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif file_task == "Image Processing":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🖼️ Image Processing</h3>', unsafe_allow_html=True)
        
        st.info("Upload an image for AI-powered processing")
        process_image = st.file_uploader("Choose image:", type=['jpg', 'jpeg', 'png'], key="process_image")
        
        if process_image is not None:
            try:
                # Check for PIL
                try:
                    from PIL import Image
                    import numpy as np
                except ImportError:
                    st.error("❌ PIL/Pillow is not available. Please install Pillow for image processing.")
                    st.stop()
                
                # Load image
                img = Image.open(process_image)
                st.image(img, caption="Original Image", use_column_width=True)
                
                # Image processing options
                process_option = st.selectbox("Processing Option:", [
                    "Grayscale", "Resize", "Rotate", "Flip", "Enhance"
                ])
                
                if st.button("🔄 Process Image", key="process_img_btn"):
                    if process_option == "Grayscale":
                        processed_img = img.convert('L')
                    elif process_option == "Resize":
                        width, height = img.size
                        new_size = (width//2, height//2)
                        processed_img = img.resize(new_size)
                    elif process_option == "Rotate":
                        processed_img = img.rotate(90)
                    elif process_option == "Flip":
                        processed_img = img.transpose(Image.FLIP_LEFT_RIGHT)
                    elif process_option == "Enhance":
                        from PIL import ImageEnhance
                        enhancer = ImageEnhance.Contrast(img)
                        processed_img = enhancer.enhance(1.5)
                    
                    st.image(processed_img, caption=f"Processed: {process_option}", use_column_width=True)
                    
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif file_task == "Document Summary":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📄 Document Summary</h3>', unsafe_allow_html=True)
        
        st.info("Upload a document for AI-powered summarization")
        summary_file = st.file_uploader("Choose document:", type=['txt', 'pdf'], key="summary_file")
        
        if summary_file is not None:
            try:
                # Extract text content
                if summary_file.type == "text/plain":
                    content = summary_file.read().decode()
                elif summary_file.type == "application/pdf":
                    try:
                        import PyPDF2
                        pdf_reader = PyPDF2.PdfReader(summary_file)
                        content = ""
                        for page in pdf_reader.pages:
                            content += page.extract_text()
                    except ImportError:
                        st.error("❌ PyPDF2 is not available. Please install PyPDF2 for PDF processing.")
                        st.stop()
                
                st.markdown("**Document Content Preview:**")
                st.text(content[:500] + "..." if len(content) > 500 else content)
                
                if st.button("🤖 Generate Summary", key="summary_btn"):
                    if not GEMINI_AVAILABLE:
                        st.error("❌ Gemini AI is not available. Please set the GEMINI_API_KEY environment variable.")
                    else:
                        try:
                            # Use Gemini AI for summarization
                            prompt = f"Please provide a concise summary of the following text in 2-3 sentences:\n\n{content[:2000]}"
                            response = model.generate_content(prompt)
                            
                            st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                            st.markdown("**AI Generated Summary:**")
                            st.markdown(response.text)
                            st.markdown('</div>', unsafe_allow_html=True)
                            
                        except Exception as e:
                            st.markdown(f'<div class="error-message">❌ AI Summary Error: {str(e)}</div>', unsafe_allow_html=True)
                        
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif file_task == "File Converter":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔄 File Converter</h3>', unsafe_allow_html=True)
        
        st.info("Convert files between different formats")
        convert_file = st.file_uploader("Choose file to convert:", type=['jpg', 'jpeg', 'png', 'txt'], key="convert_file")
        
        if convert_file is not None:
            target_format = st.selectbox("Convert to:", ["PNG", "JPG", "TXT"])
            
            if st.button("🔄 Convert File", key="convert_btn"):
                try:
                    if convert_file.type.startswith("image/"):
                        try:
                            from PIL import Image
                            img = Image.open(convert_file)
                        except ImportError:
                            st.error("❌ PIL/Pillow is not available. Please install Pillow for image processing.")
                            st.stop()
                        
                        if target_format == "PNG":
                            # Convert to PNG
                            st.success("✅ File converted to PNG format!")
                            st.image(img, caption="Converted Image", use_column_width=True)
                        elif target_format == "JPG":
                            # Convert to JPG
                            rgb_img = img.convert('RGB')
                            st.success("✅ File converted to JPG format!")
                            st.image(rgb_img, caption="Converted Image", use_column_width=True)
                    
                    elif convert_file.type == "text/plain" and target_format == "TXT":
                        st.success("✅ File is already in TXT format!")
                        content = convert_file.read().decode()
                        st.text(content)
                        
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# Cloud Infrastructure
elif selected == "☁️ Cloud Infrastructure":
    st.markdown('<h2 class="cyber-header">☁️ Cloud Infrastructure</h2>', unsafe_allow_html=True)
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-subheader">AWS & Cloud Management</h3>', unsafe_allow_html=True)
    
    cloud_task = st.selectbox("Cloud Operation:", [
        "AWS EC2 Management", "S3 Bucket Operations", "CloudWatch Monitoring", "IAM User Management"
    ])
    
    if cloud_task == "AWS EC2 Management":
        st.info("AWS credentials required for EC2 operations")
        
        # AWS Configuration
        aws_access_key = st.text_input("AWS Access Key ID:", type="password")
        aws_secret_key = st.text_input("AWS Secret Access Key:", type="password")
        region = st.selectbox("AWS Region:", ["us-east-1", "us-west-2", "eu-west-1", "ap-south-1"])
        
        if BOTO3_AVAILABLE and aws_access_key and aws_secret_key:
            try:
                ec2_client = boto3.client(
                    'ec2',
                    aws_access_key_id=aws_access_key,
                    aws_secret_access_key=aws_secret_key,
                    region_name=region
                )
                
                if st.button("📋 List EC2 Instances", key="list_ec2_btn"):
                    response = ec2_client.describe_instances()
                    instances = []
                    for reservation in response['Reservations']:
                        for instance in reservation['Instances']:
                            instances.append({
                                'Instance ID': instance['InstanceId'],
                                'State': instance['State']['Name'],
                                'Type': instance['InstanceType'],
                                'Launch Time': str(instance['LaunchTime'])
                            })
                    
                    if instances:
                        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                        st.markdown("**EC2 Instances:**")
                        st.dataframe(instances)
                        st.markdown('</div>', unsafe_allow_html=True)
                    else:
                        st.info("No EC2 instances found")
                        
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ AWS Error: {str(e)}</div>', unsafe_allow_html=True)
        else:
            st.warning("Please provide AWS credentials or boto3 is not available.")
    st.markdown('</div>', unsafe_allow_html=True)

# Kubernetes Control
elif selected == "⚙️ Kubernetes Control":
    st.markdown('<h2 class="cyber-header">⚙️ Kubernetes Control</h2>', unsafe_allow_html=True)
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-subheader">K8s Cluster Management</h3>', unsafe_allow_html=True)
    
    k8s_task = st.selectbox("Kubernetes Operation:", [
        "Cluster Info", "Pod Management", "Service Management", "Deployment Control"
    ])
    
    if k8s_task == "Cluster Info":
        st.info("Kubernetes cluster access required")
        
        if st.button("📊 Get Cluster Info", key="cluster_info_btn"):
            try:
                # This would require kubectl configuration
                st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                st.markdown("**Cluster Information:**")
                st.info("Kubernetes cluster information would be displayed here")
                st.markdown('</div>', unsafe_allow_html=True)
            except Exception as e:
                st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Prompt Engineering Lab
elif selected == "🎯 Prompt Engineering Lab":
    st.markdown('<h2 class="cyber-header">🎯 Prompt Engineering Lab</h2>', unsafe_allow_html=True)
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-subheader">AI Prompt Optimization</h3>', unsafe_allow_html=True)
    
    prompt_task = st.selectbox("Prompt Task:", [
        "Prompt Testing", "Response Comparison", "Prompt Templates", "Chain of Thought"
    ])
    
    if prompt_task == "Prompt Testing":
        base_prompt = st.text_area("Base Prompt:", placeholder="Write a story about...")
        variations = st.multiselect("Prompt Variations:", [
            "Add specific details", "Include dialogue", "Set a tone", "Add constraints"
        ])
        
        if st.button("🚀 Test Prompts", key="test_prompts_btn"):
            if base_prompt:
                if not GEMINI_AVAILABLE:
                    st.error("❌ Gemini AI is not available. Please set the GEMINI_API_KEY environment variable.")
                else:
                    try:
                        # Test base prompt
                        base_response = model.generate_content(base_prompt)
                        
                        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                        st.markdown("**Base Prompt Response:**")
                        st.markdown(base_response.text)
                        st.markdown('</div>', unsafe_allow_html=True)
                        
                        # Test variations
                        for variation in variations:
                            enhanced_prompt = f"{base_prompt}\n\nVariation: {variation}"
                            enhanced_response = model.generate_content(enhanced_prompt)
                            
                            st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
                            st.markdown(f"**Enhanced Prompt ({variation}):**")
                            st.markdown(enhanced_response.text)
                            st.markdown('</div>', unsafe_allow_html=True)
                            
                    except Exception as e:
                        st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
            else:
                st.warning("Please enter a base prompt")
    st.markdown('</div>', unsafe_allow_html=True)

# Computer Vision Zone
elif selected == "👁️ Computer Vision Zone":
    st.markdown('<h2 class="cyber-header">👁️ Computer Vision Zone</h2>', unsafe_allow_html=True)
    st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
    st.markdown('<h3 class="cyber-subheader">OpenCV & Image Processing</h3>', unsafe_allow_html=True)
    
    cv_task = st.selectbox("Computer Vision Task:", [
        "Image Upload & Display", "Basic Image Processing", "Face Detection", "Object Recognition"
    ])
    
    if cv_task == "Image Upload & Display":
        uploaded_image = st.file_uploader("Choose an image", type=['jpg', 'jpeg', 'png', 'bmp'])
        
        if uploaded_image is not None:
            st.markdown('<div class="success-message">✅ Image uploaded successfully!</div>', unsafe_allow_html=True)
            
            # Display image
            st.image(uploaded_image, caption=uploaded_image.name, use_column_width=True)
            
            # Image information
            st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
            st.markdown("**Image Information:**")
            st.write(f"**Filename:** {uploaded_image.name}")
            st.write(f"**Size:** {uploaded_image.size} bytes")
            st.write(f"**Type:** {uploaded_image.type}")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Basic image processing options
            if st.button("🔍 Process Image", key="process_img_btn"):
                try:
                    # Check for OpenCV and PIL
                    try:
                        import cv2
                        import numpy as np
                        from PIL import Image
                    except ImportError as e:
                        st.error(f"❌ Required libraries not available: {str(e)}")
                        st.info("Please install: opencv-python, numpy, Pillow")
                        st.stop()
                    
                    # Convert to OpenCV format
                    image = Image.open(uploaded_image)
                    opencv_image = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
                    
                    # Basic processing
                    gray = cv2.cvtColor(opencv_image, cv2.COLOR_BGR2GRAY)
                    blurred = cv2.GaussianBlur(gray, (5, 5), 0)
                    edges = cv2.Canny(blurred, 50, 150)
                    
                    # Display processed images
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.image(gray, caption="Grayscale", use_column_width=True)
                    
                    with col2:
                        st.image(blurred, caption="Blurred", use_column_width=True)
                    
                    with col3:
                        st.image(edges, caption="Edge Detection", use_column_width=True)
                        
                except Exception as e:
                    st.markdown(f'<div class="error-message">❌ Error: {str(e)}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# JavaScript Development
elif selected == "⚡ JavaScript Development":
    st.markdown('<h2 class="cyber-header">⚡ JavaScript Development</h2>', unsafe_allow_html=True)
    
    js_task = st.selectbox("JavaScript Task:", [
        "Take Photo with JavaScript", "Send Email via JavaScript", "Send Photo to Email", 
        "Record Video and Email", "Send WhatsApp Message"
    ])
    
    if js_task == "Take Photo with JavaScript":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📸 Take Photo Using JavaScript</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **JavaScript Webcam Access and Photo Capture:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>Photo Capture</title>
        </head>
        <body>
            <video id="video" width="640" height="480" autoplay></video>
            <canvas id="canvas" width="640" height="480" style="display:none;"></canvas>
            <br>
            <button id="capture">Take Photo</button>
            <img id="photo" alt="Captured photo">
            
            <script>
                const video = document.getElementById('video');
                const canvas = document.getElementById('canvas');
                const captureButton = document.getElementById('capture');
                const photo = document.getElementById('photo');
                
                // Access webcam
                navigator.mediaDevices.getUserMedia({ video: true })
                    .then(stream => {
                        video.srcObject = stream;
                    })
                    .catch(err => console.error('Error:', err));
                
                // Capture photo
                captureButton.addEventListener('click', () => {
                    const context = canvas.getContext('2d');
                    context.drawImage(video, 0, 0, 640, 480);
                    photo.src = canvas.toDataURL('image/png');
                });
            </script>
        </body>
        </html>
        ```
        
        **Key Features:**
        - Uses `getUserMedia()` API for webcam access
        - Canvas element for photo capture
        - Real-time video preview
        - Photo download capability
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif js_task == "Send Email via JavaScript":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📧 Send Email Using JavaScript</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **EmailJS Integration for Sending Emails:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>Email Sender</title>
            <script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@3/dist/email.min.js"></script>
        </head>
        <body>
            <form id="emailForm">
                <input type="email" id="toEmail" placeholder="Recipient Email" required>
                <input type="text" id="subject" placeholder="Subject" required>
                <textarea id="message" placeholder="Message" required></textarea>
                <button type="submit">Send Email</button>
            </form>
            
            <script>
                emailjs.init("YOUR_USER_ID");
                
                document.getElementById('emailForm').addEventListener('submit', function(e) {
                    e.preventDefault();
                    
                    const templateParams = {
                        to_email: document.getElementById('toEmail').value,
                        subject: document.getElementById('subject').value,
                        message: document.getElementById('message').value
                    };
                    
                    emailjs.send('YOUR_SERVICE_ID', 'YOUR_TEMPLATE_ID', templateParams)
                        .then(response => {
                            alert('Email sent successfully!');
                        })
                        .catch(error => {
                            console.error('Error:', error);
                            alert('Failed to send email');
                        });
                });
            </script>
        </body>
        </html>
        ```
        
        **Setup Steps:**
        1. Sign up at EmailJS.com
        2. Create email service (Gmail, Outlook, etc.)
        3. Create email template
        4. Replace placeholders with your IDs
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif js_task == "Send Photo to Email":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📤 Send Captured Photo via Email</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Combining Photo Capture with Email:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>Photo Email Sender</title>
            <script src="https://cdn.jsdelivr.net/npm/@emailjs/browser@3/dist/email.min.js"></script>
        </head>
        <body>
            <video id="video" width="640" height="480" autoplay></video>
            <canvas id="canvas" width="640" height="480" style="display:none;"></canvas>
            <br>
            <button id="capture">Take Photo</button>
            <button id="sendEmail">Send Photo via Email</button>
            <img id="photo" alt="Captured photo">
            
            <script>
                let capturedPhoto = null;
                
                // Photo capture logic (same as before)
                // ... webcam access code ...
                
                document.getElementById('sendEmail').addEventListener('click', () => {
                    if (!capturedPhoto) {
                        alert('Please capture a photo first');
                        return;
                    }
                    
                    const templateParams = {
                        to_email: 'recipient@email.com',
                        subject: 'Photo from Webcam',
                        message: 'Here is the captured photo',
                        photo: capturedPhoto
                    };
                    
                    emailjs.send('YOUR_SERVICE_ID', 'YOUR_TEMPLATE_ID', templateParams)
                        .then(response => {
                            alert('Photo email sent successfully!');
                        })
                        .catch(error => {
                            console.error('Error:', error);
                        });
                });
            </script>
        </body>
        </html>
        ```
        
        **Features:**
        - Photo capture + email integration
        - Base64 image encoding
        - EmailJS template support
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif js_task == "Record Video and Email":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🎥 Record Video and Send via Email</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Video Recording with MediaRecorder API:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>Video Recorder</title>
        </head>
        <body>
            <video id="video" width="640" height="480" autoplay></video>
            <br>
            <button id="startRecord">Start Recording</button>
            <button id="stopRecord">Stop Recording</button>
            <button id="sendVideo">Send Video via Email</button>
            <video id="recordedVideo" controls style="display:none;"></video>
            
            <script>
                let mediaRecorder;
                let recordedChunks = [];
                
                navigator.mediaDevices.getUserMedia({ video: true, audio: true })
                    .then(stream => {
                        document.getElementById('video').srcObject = stream;
                        mediaRecorder = new MediaRecorder(stream);
                        
                        mediaRecorder.ondataavailable = (event) => {
                            if (event.data.size > 0) {
                                recordedChunks.push(event.data);
                            }
                        };
                        
                        mediaRecorder.onstop = () => {
                            const blob = new Blob(recordedChunks, { type: 'video/webm' });
                            const url = URL.createObjectURL(blob);
                            document.getElementById('recordedVideo').src = url;
                            document.getElementById('recordedVideo').style.display = 'block';
                        };
                    });
                
                document.getElementById('startRecord').addEventListener('click', () => {
                    recordedChunks = [];
                    mediaRecorder.start();
                });
                
                document.getElementById('stopRecord').addEventListener('click', () => {
                    mediaRecorder.stop();
                });
            </script>
        </body>
        </html>
        ```
        
        **Key Features:**
        - MediaRecorder API for video recording
        - Audio + video support
        - WebM format output
        - Blob creation for email attachment
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif js_task == "Send WhatsApp Message":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📱 Send WhatsApp Message via JavaScript</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **WhatsApp Integration Methods:**
        
        **Method 1: WhatsApp Web URL Scheme**
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>WhatsApp Sender</title>
        </head>
        <body>
            <input type="tel" id="phone" placeholder="Phone number (with country code)">
            <textarea id="message" placeholder="Message"></textarea>
            <button onclick="sendWhatsApp()">Send WhatsApp Message</button>
            
            <script>
                function sendWhatsApp() {
                    const phone = document.getElementById('phone').value;
                    const message = document.getElementById('message').value;
                    
                    if (!phone || !message) {
                        alert('Please fill in all fields');
                        return;
                    }
                    
                    // WhatsApp Web URL scheme
                    const whatsappUrl = `https://wa.me/${phone}?text=${encodeURIComponent(message)}`;
                    window.open(whatsappUrl, '_blank');
                }
            </script>
        </body>
        </html>
        ```
        
        **Method 2: WhatsApp Business API**
        ```javascript
        // Using WhatsApp Business API (requires setup)
        const axios = require('axios');
        
        async function sendWhatsAppAPI(phone, message) {
            try {
                const response = await axios.post('https://graph.facebook.com/v17.0/YOUR_PHONE_NUMBER_ID/messages', {
                    messaging_product: 'whatsapp',
                    to: phone,
                    type: 'text',
                    text: { body: message }
                }, {
                    headers: {
                        'Authorization': 'Bearer YOUR_ACCESS_TOKEN',
                        'Content-Type': 'application/json'
                    }
                });
                
                return response.data;
            } catch (error) {
                console.error('Error:', error);
                throw error;
            }
        }
        ```
        
        **Features:**
        - URL scheme for direct WhatsApp Web opening
        - Business API for automated messaging
        - Phone number validation
        - Message encoding
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Jenkins Automation
if selected == "🔧 Jenkins Automation":
    st.markdown('<h2 class="cyber-header">🔧 Jenkins Automation</h2>', unsafe_allow_html=True)
    
    jenkins_task = st.selectbox("Jenkins Task:", [
        "Jenkins Case Study", "Docker Installation Job", "Kubernetes Pod Launch", 
        "Multi-Node K8s Setup", "Communication Jobs", "YouTube Analytics Job"
    ])
    
    if jenkins_task == "Jenkins Case Study":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📊 Jenkins Case Study - Company Benefits</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **How Companies Use Jenkins and Their Benefits:**
        
        **1. Netflix - Microservices CI/CD**
        - **Challenge:** Deploy 1000+ microservices daily
        - **Solution:** Jenkins + Spinnaker pipeline
        - **Benefits:** 99.99% deployment success rate, 50% faster releases
        
        **2. LinkedIn - Large-Scale Development**
        - **Challenge:** 1000+ developers, multiple codebases
        - **Solution:** Jenkins with custom plugins
        - **Benefits:** 90% reduction in build time, improved code quality
        
        **3. Facebook - Mobile App Development**
        - **Challenge:** iOS/Android app deployment
        - **Solution:** Jenkins + Fastlane automation
        - **Benefits:** Automated testing, faster app store releases
        
        **4. Uber - Ride-Sharing Platform**
        - **Challenge:** Complex microservices architecture
        - **Solution:** Jenkins + Kubernetes integration
        - **Benefits:** Zero-downtime deployments, improved reliability
        
        **5. Spotify - Music Streaming**
        - **Challenge:** Continuous delivery for 300+ services
        - **Solution:** Jenkins + Docker pipeline
        - **Benefits:** 80% faster deployment, reduced manual errors
        
        **Key Benefits Across Companies:**
        - **Automation:** Reduced manual intervention, 24/7 operation
        - **Speed:** Faster build, test, and deployment cycles
        - **Quality:** Automated testing, consistent environments
        - **Scalability:** Handle multiple projects and teams
        - **Integration:** Connect with various tools and platforms
        - **Cost Savings:** Reduced infrastructure and operational costs
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif jenkins_task == "Docker Installation Job":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🐳 Jenkins Job to Install Docker and Launch Containers</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Jenkins Pipeline for Docker Automation:**
        
        **1. Jenkinsfile (Declarative Pipeline)**
        ```groovy
        pipeline {
            agent any
            
            environment {
                DOCKER_IMAGE = 'nginx:latest'
                CONTAINER_NAME = 'web-server'
            }
            
            stages {
                stage('Checkout') {
                    steps {
                        checkout scm
                    }
                }
                
                stage('Install Docker') {
                    steps {
                        script {
                            if (isUnix()) {
                                sh '''
                                    # Update package list
                                    sudo apt-get update
                                    
                                    # Install prerequisites
                                    sudo apt-get install -y apt-transport-https ca-certificates curl gnupg lsb-release
                                    
                                    # Add Docker GPG key
                                    curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg
                                    
                                    # Add Docker repository
                                    echo "deb [arch=amd64 signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
                                    
                                    # Install Docker
                                    sudo apt-get update
                                    sudo apt-get install -y docker-ce docker-ce-cli containerd.io
                                    
                                    # Start Docker service
                                    sudo systemctl start docker
                                    sudo systemctl enable docker
                                    
                                    # Add user to docker group
                                    sudo usermod -aG docker $USER
                                '''
                            } else {
                                bat '''
                                    # Windows Docker installation
                                    choco install docker-desktop -y
                                '''
                            }
                        }
                    }
                }
                
                stage('Launch Container') {
                    steps {
                        script {
                            if (isUnix()) {
                                sh '''
                                    # Pull Docker image
                                    sudo docker pull ${DOCKER_IMAGE}
                                    
                                    # Stop and remove existing container
                                    sudo docker stop ${CONTAINER_NAME} || true
                                    sudo docker rm ${CONTAINER_NAME} || true
                                    
                                    # Launch new container
                                    sudo docker run -d --name ${CONTAINER_NAME} -p 80:80 ${DOCKER_IMAGE}
                                    
                                    # Verify container is running
                                    sudo docker ps | grep ${CONTAINER_NAME}
                                '''
                            }
                        }
                    }
                }
                
                stage('Test Container') {
                    steps {
                        script {
                            if (isUnix()) {
                                sh '''
                                    # Wait for container to be ready
                                    sleep 10
                                    
                                    # Test HTTP response
                                    curl -f http://localhost:80 || exit 1
                                    
                                    echo "Container is running successfully!"
                                '''
                            }
                        }
                    }
                }
            }
            
            post {
                always {
                    script {
                        if (isUnix()) {
                            sh '''
                                # Show container logs
                                sudo docker logs ${CONTAINER_NAME}
                                
                                # Show container status
                                sudo docker ps -a
                            '''
                        }
                    }
                }
            }
        }
        ```
        
        **2. Key Features:**
        - Cross-platform support (Linux/Windows)
        - Automatic Docker installation
        - Container lifecycle management
        - Health checks and testing
        - Comprehensive logging
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif jenkins_task == "Kubernetes Pod Launch":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">⚙️ Launch Kubernetes Pods and Expose Services</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Jenkins Pipeline for Kubernetes Operations:**
        
        **1. Jenkinsfile with Kubernetes Integration**
        ```groovy
        pipeline {
            agent any
    
            environment {
                KUBECONFIG = credentials('kubeconfig')
                NAMESPACE = 'jenkins-demo'
                APP_NAME = 'web-app'
            }
            
            stages {
                stage('Setup Kubernetes') {
                    steps {
                        script {
                            sh '''
                                # Verify kubectl access
                                kubectl cluster-info
                                kubectl get nodes
                                
                                # Create namespace if it doesn't exist
                                kubectl create namespace ${NAMESPACE} --dry-run=client -o yaml | kubectl apply -f -
                            '''
                        }
                    }
                }
                
                stage('Deploy Application') {
                    steps {
                        script {
                            // Create deployment YAML
                            writeFile file: 'deployment.yaml', text: """
                                apiVersion: apps/v1
                                kind: Deployment
                                metadata:
                                  name: ${APP_NAME}
                                  namespace: ${NAMESPACE}
                                spec:
                                  replicas: 3
                                  selector:
                                    matchLabels:
                                      app: ${APP_NAME}
                                  template:
                                    metadata:
                                      labels:
                                        app: ${APP_NAME}
                                    spec:
                                      containers:
                                      - name: ${APP_NAME}
                                        image: nginx:latest
                                        ports:
                                        - containerPort: 80
                                        resources:
                                          requests:
                                            memory: "64Mi"
                                            cpu: "250m"
                                          limits:
                                            memory: "128Mi"
                                            cpu: "500m"
                            """
                            
                            // Apply deployment
                            sh 'kubectl apply -f deployment.yaml'
                            
                            // Wait for deployment to be ready
                            sh 'kubectl rollout status deployment/${APP_NAME} -n ${NAMESPACE}'
                        }
                    }
                }
                
                stage('Expose Service') {
                    steps {
                        script {
                            // Create service YAML
                            writeFile file: 'service.yaml', text: """
                                apiVersion: v1
                                kind: Service
                                metadata:
                                  name: ${APP_NAME}-service
                                  namespace: ${NAMESPACE}
                                spec:
                                  selector:
                                    app: ${APP_NAME}
                                  ports:
                                  - protocol: TCP
                                    port: 80
                                    targetPort: 80
                                  type: LoadBalancer
                            """
                            
                            // Apply service
                            sh 'kubectl apply -f service.yaml'
                            
                            // Wait for service to be ready
                            sh 'kubectl get service ${APP_NAME}-service -n ${NAMESPACE}'
                        }
                    }
                }
                
                stage('Verify Deployment') {
                    steps {
                        script {
                            sh '''
                                # Check pods
                                kubectl get pods -n ${NAMESPACE}
                                
                                # Check services
                                kubectl get services -n ${NAMESPACE}
                                
                                # Check endpoints
                                kubectl get endpoints -n ${NAMESPACE}
                                
                                # Test connectivity
                                kubectl run test-pod --image=busybox --rm -it --restart=Never -- wget -qO- ${APP_NAME}-service.${NAMESPACE}.svc.cluster.local
                            '''
                        }
                    }
                }
            }
            
            post {
                always {
                    script {
                        sh '''
                            # Show application logs
                            kubectl logs -l app=${APP_NAME} -n ${NAMESPACE} --tail=50
                            
                            # Show resource usage
                            kubectl top pods -n ${NAMESPACE}
                        '''
                    }
                }
            }
        }
        ```
        
        **2. Prerequisites:**
        - Jenkins with Kubernetes plugin
        - kubectl configured with cluster access
        - Kubernetes cluster running
        - Proper RBAC permissions
        
        **3. Features:**
        - Dynamic YAML generation
        - Multi-replica deployment
        - Service exposure
        - Health verification
        - Resource monitoring
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif jenkins_task == "Multi-Node K8s Setup":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🚀 Multi-Node Kubernetes Cluster Setup with Jenkins</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Automated Multi-Node Kubernetes Cluster Setup:**
        
        **1. Jenkins Pipeline for Cluster Setup**
        ```groovy
        pipeline {
            agent any
            
            environment {
                MASTER_NODE = 'k8s-master'
                WORKER_NODES = ['k8s-worker1', 'k8s-worker2', 'k8s-worker3']
                SSH_CREDENTIALS = credentials('k8s-ssh-key')
            }
            
            stages {
                stage('Prepare Master Node') {
                    steps {
                        script {
                            sh '''
                                # Install Docker on master
                                ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                    sudo apt-get update
                                    sudo apt-get install -y docker.io
                                    sudo systemctl start docker
                                    sudo systemctl enable docker
                                '
                                
                                # Install kubeadm, kubelet, kubectl
                                ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                    curl -s https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key add -
                                    echo "deb https://apt.kubernetes.io/ kubernetes-xenial main" | sudo tee /etc/apt/sources.list.d/kubernetes.list
                                    sudo apt-get update
                                    sudo apt-get install -y kubelet kubeadm kubectl
                                    sudo apt-mark hold kubelet kubeadm kubectl
                                '
                                
                                # Initialize master node
                                ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                    sudo kubeadm init --pod-network-cidr=10.244.0.0/16
                                    mkdir -p $HOME/.kube
                                    sudo cp -i /etc/kubernetes/admin.conf $HOME/.kube/config
                                    sudo chown $(id -u):$(id -g) $HOME/.kube/config
                                '
                                
                                # Get join command
                                JOIN_CMD=$(ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} 'sudo kubeadm token create --print-join-command')
                                echo "JOIN_CMD=${JOIN_CMD}" > join-command.txt
                            '''
                        }
                    }
                }
                
                stage('Setup Worker Nodes') {
                    steps {
                        script {
                            def joinCommand = readFile('join-command.txt').trim()
                            
                            WORKER_NODES.each { node ->
                                sh '''
                                    # Install Docker on worker
                                    ssh -i ${SSH_CREDENTIALS} ubuntu@${node} "
                                        sudo apt-get update
                                        sudo apt-get install -y docker.io
                                        sudo systemctl start docker
                                        sudo systemctl enable docker
                                    "
                                    
                                    # Install kubeadm, kubelet, kubectl
                                    ssh -i ${SSH_CREDENTIALS} ubuntu@${node} "
                                        curl -s https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo apt-key add -
                                        echo 'deb https://apt.kubernetes.io/ kubernetes-xenial main' | sudo tee /etc/apt/sources.list.d/kubernetes.list
                                        sudo apt-get update
                                        sudo apt-get install -y kubelet kubeadm kubectl
                                        sudo apt-mark hold kubelet kubeadm kubectl
                                    "
                                    
                                    # Join cluster
                                    ssh -i ${SSH_CREDENTIALS} ubuntu@${node} "sudo ${joinCommand}"
                                '''
                            }
                        }
                    }
                }
                
                stage('Install Network Plugin') {
                    steps {
                        script {
                            sh '''
                                # Install Flannel network plugin
                                ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                    kubectl apply -f https://raw.githubusercontent.com/coreos/flannel/master/Documentation/kube-flannel.yml
                                '
                                
                                # Wait for nodes to be ready
                                ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                    kubectl wait --for=condition=Ready nodes --all --timeout=300s
                                '
                            '''
                        }
                    }
                }
                
                stage('Verify Cluster') {
                    steps {
                        script {
                            sh '''
                                # Check cluster status
                                ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                    kubectl get nodes
                                    kubectl get pods --all-namespaces
                                    kubectl cluster-info
                                '
                                
                                # Test cluster functionality
                                ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                    kubectl run nginx --image=nginx --replicas=3
                                    kubectl expose deployment nginx --port=80 --type=LoadBalancer
                                    kubectl wait --for=condition=available deployment/nginx --timeout=300s
                                '
                            '''
                        }
                    }
                }
            }
            
            post {
                always {
                    script {
                        sh '''
                            # Show final cluster status
                            ssh -i ${SSH_CREDENTIALS} ubuntu@${MASTER_NODE} '
                                echo "=== Cluster Nodes ==="
                                kubectl get nodes -o wide
                                echo "=== Cluster Info ==="
                                kubectl cluster-info
                                echo "=== All Pods ==="
                                kubectl get pods --all-namespaces
                            '''
                        }
                    }
                }
            }
        }
        ```
        
        **2. Prerequisites:**
        - Multiple Ubuntu servers (1 master + N workers)
        - SSH key-based authentication
        - Jenkins with SSH plugin
        - Proper network connectivity
        
        **3. Features:**
        - Automated Docker installation
        - Kubernetes package management
        - Master node initialization
        - Worker node joining
        - Network plugin installation
        - Cluster verification
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif jenkins_task == "Communication Jobs":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📱 Jenkins Jobs for Communication Tasks</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Jenkins Pipeline for Communication Automation:**
        
        **1. Multi-Communication Jenkinsfile**
        ```groovy
        pipeline {
            agent any
            
            environment {
                EMAIL_RECIPIENT = 'admin@company.com'
                WHATSAPP_NUMBER = '+1234567890'
                SMS_NUMBER = '+1234567890'
                YOUTUBE_VIDEO_ID = 'dQw4w9WgXcQ'
            }
            
            stages {
                stage('Send Email') {
                    steps {
                        script {
                            emailext (
                                subject: "Jenkins Build ${env.BUILD_NUMBER} Status",
                                body: """
                                    <h2>Build Information</h2>
                                    <p><strong>Build Number:</strong> ${env.BUILD_NUMBER}</p>
                                    <p><strong>Build Status:</strong> ${env.BUILD_STATUS}</p>
                                    <p><strong>Job Name:</strong> ${env.JOB_NAME}</p>
                                    <p><strong>Build URL:</strong> <a href="${env.BUILD_URL}">${env.BUILD_URL}</a></p>
                                    <p><strong>Duration:</strong> ${currentBuild.durationString}</p>
                                """,
                                to: "${EMAIL_RECIPIENT}",
                                mimeType: 'text/html'
                            )
                        }
                    }
                }
                
                stage('Send SMS') {
                    steps {
                        script {
                            // Using Twilio API for SMS
                            sh '''
                                curl -X POST "https://api.twilio.com/2010-04-01/Accounts/${TWILIO_ACCOUNT_SID}/Messages" \
                                    -u "${TWILIO_ACCOUNT_SID}:${TWILIO_AUTH_TOKEN}" \
                                    -d "To=${SMS_NUMBER}" \
                                    -d "From=${TWILIO_FROM_NUMBER}" \
                                    -d "Body=Jenkins build ${BUILD_NUMBER} completed with status: ${BUILD_STATUS}"
                            '''
                        }
                    }
                }
                
                stage('Send WhatsApp') {
                    steps {
                        script {
                            // Using WhatsApp Business API
                            sh '''
                                curl -X POST "https://graph.facebook.com/v17.0/${WHATSAPP_PHONE_ID}/messages" \
                                    -H "Authorization: Bearer ${WHATSAPP_ACCESS_TOKEN}" \
                                    -H "Content-Type: application/json" \
                                    -d '{
                                        "messaging_product": "whatsapp",
                                        "to": "'${WHATSAPP_NUMBER}'",
                                        "type": "text",
                                        "text": {"body": "Jenkins build '${BUILD_NUMBER}' completed with status: '${BUILD_STATUS}'"}
                                    }'
                            '''
                        }
                    }
                }
                
                stage('Download YouTube Video') {
                    steps {
                        script {
                            sh '''
                                # Install yt-dlp
                                sudo apt-get update
                                sudo apt-get install -y yt-dlp
                                
                                # Download video
                                yt-dlp -f "best[height<=720]" -o "youtube_video_${BUILD_NUMBER}.%(ext)s" "https://www.youtube.com/watch?v=${YOUTUBE_VIDEO_ID}"
                                
                                # Upload to artifact storage
                                curl -X POST "https://api.cloudinary.com/v1_1/${CLOUDINARY_CLOUD_NAME}/video/upload" \
                                    -F "file=@youtube_video_${BUILD_NUMBER}.mp4" \
                                    -F "public_id=jenkins_video_${BUILD_NUMBER}" \
                                    -F "api_key=${CLOUDINARY_API_KEY}" \
                                    -F "timestamp=${env.BUILD_TIMESTAMP}"
                            '''
                        }
                    }
                }
            }
            
            post {
                success {
                    script {
                        emailext (
                            subject: "✅ Build ${env.BUILD_NUMBER} Success",
                            body: "All communication tasks completed successfully!",
                            to: "${EMAIL_RECIPIENT}"
                        )
                    }
                }
                failure {
                    script {
                        emailext (
                            subject: "❌ Build ${env.BUILD_NUMBER} Failed",
                            body: "Build failed. Check Jenkins console for details.",
                            to: "${EMAIL_RECIPIENT}"
                        )
                    }
                }
            }
        }
        ```
        
        **2. Required Credentials:**
        - Twilio account (SMS)
        - WhatsApp Business API
        - Cloudinary account (video storage)
        - Email server configuration
        
        **3. Features:**
        - Multi-channel communication
        - YouTube video download
        - Cloud storage integration
        - Build status notifications
        - Error handling
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif jenkins_task == "YouTube Analytics Job":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📊 Jenkins Job for YouTube Video Analytics</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Automated YouTube Analytics Collection:**
        
        **1. Jenkins Pipeline for YouTube Analytics**
        ```groovy
        pipeline {
            agent any
    
            environment {
                YOUTUBE_API_KEY = credentials('youtube-api-key')
                CHANNEL_ID = 'UC_x5XG1OV2P6uZZ5FSM9Ttw'
                OUTPUT_FILE = "youtube_analytics_${env.BUILD_NUMBER}.json"
            }
            
            stages {
                stage('Setup Environment') {
                    steps {
                        script {
                            sh '''
                                # Install required tools
                                sudo apt-get update
                                sudo apt-get install -y python3 python3-pip jq curl
                                pip3 install google-api-python-client pandas
                            '''
                        }
                    }
                }
                
                stage('Collect Video Data') {
                    steps {
                        script {
                            // Create Python script for YouTube API
                            writeFile file: 'youtube_analytics.py', text: '''
                                from googleapiclient.discovery import build
                                import json
                                import pandas as pd
                                from datetime import datetime
                                
                                def get_youtube_analytics(api_key, channel_id):
                                    youtube = build('youtube', 'v3', developerKey=api_key)
                                    
                                    # Get channel's uploaded videos
                                    request = youtube.search().list(
                                        part='snippet',
                                        channelId=channel_id,
                                        order='date',
                                        type='video',
                                        maxResults=50
                                    )
                                    
                                    videos = []
                                    while request:
                                        response = request.execute()
                                        
                                        for item in response['items']:
                                            video_id = item['id']['videoId']
                                            
                                            # Get video statistics
                                            stats_request = youtube.videos().list(
                                                part='statistics,snippet,contentDetails',
                                                id=video_id
                                            )
                                            stats_response = stats_request.execute()
                                            
                                            if stats_response['items']:
                                                video_data = stats_response['items'][0]
                                                snippet = video_data['snippet']
                                                statistics = video_data['statistics']
                                                content_details = video_data['contentDetails']
                                                
                                                video_info = {
                                                    'video_id': video_id,
                                                    'title': snippet['title'],
                                                    'description': snippet['description'],
                                                    'published_at': snippet['publishedAt'],
                                                    'duration': content_details['duration'],
                                                    'view_count': int(statistics.get('viewCount', 0)),
                                                    'like_count': int(statistics.get('likeCount', 0)),
                                                    'comment_count': int(statistics.get('commentCount', 0)),
                                                    'favorite_count': int(statistics.get('favoriteCount', 0)),
                                                    'tags': snippet.get('tags', []),
                                                    'category_id': snippet.get('categoryId', ''),
                                                    'default_language': snippet.get('defaultLanguage', ''),
                                                    'default_audio_language': snippet.get('defaultAudioLanguage', ''),
                                                    'thumbnails': snippet.get('thumbnails', {}),
                                                    'channel_title': snippet.get('channelTitle', ''),
                                                    'live_broadcast_content': snippet.get('liveBroadcastContent', 'none')
                                                }
                                                videos.append(video_info)
                                        
                                        request = youtube.search().list_next(request, response)
                                    
                                    return videos
                                
                                if __name__ == "__main__":
                                    import sys
                                    api_key = sys.argv[1]
                                    channel_id = sys.argv[2]
                                    output_file = sys.argv[3]
                                    
                                    videos = get_youtube_analytics(api_key, channel_id)
                                    
                                    # Save to JSON
                                    with open(output_file, 'w') as f:
                                        json.dump(videos, f, indent=2)
                                    
                                    # Create summary
                                    total_views = sum(v['view_count'] for v in videos)
                                    total_likes = sum(v['like_count'] for v in videos)
                                    total_comments = sum(v['comment_count'] for v in videos)
                                    avg_duration = sum(len(v['duration']) for v in videos) / len(videos)
                                    
                                    summary = {
                                        'total_videos': len(videos),
                                        'total_views': total_views,
                                        'total_likes': total_likes,
                                        'total_comments': total_comments,
                                        'average_duration': avg_duration,
                                        'collection_timestamp': datetime.now().isoformat()
                                    }
                                    
                                    with open('summary.json', 'w') as f:
                                        json.dump(summary, f, indent=2)
                                    
                                    print(f"Collected data for {len(videos)} videos")
                                    print(f"Total views: {total_views:,}")
                                    print(f"Total likes: {total_likes:,}")
                                    print(f"Total comments: {total_comments:,}")
                            '''
                        }
                    }
                }
                
                stage('Execute Analytics') {
                    steps {
                        script {
                            sh '''
                                # Run YouTube analytics collection
                                python3 youtube_analytics.py "${YOUTUBE_API_KEY}" "${CHANNEL_ID}" "${OUTPUT_FILE}"
                                
                                # Check if data was collected
                                if [ -f "${OUTPUT_FILE}" ]; then
                                    echo "Analytics data collected successfully"
                                    echo "File size: $(wc -c < ${OUTPUT_FILE}) bytes"
                                    echo "Number of videos: $(jq length ${OUTPUT_FILE})"
                                else
                                    echo "Failed to collect analytics data"
                                    exit 1
                                fi
                            '''
                        }
                    }
                }
                
                stage('Generate Reports') {
                    steps {
                        script {
                            sh '''
                                # Create HTML report
                                cat > "report_${env.BUILD_NUMBER}.html" << 'EOF'
                                <!DOCTYPE html>
                                <html>
                                <head>
                                    <title>YouTube Analytics Report</title>
                                    <style>
                                        body { font-family: Arial, sans-serif; margin: 20px; }
                                        .header { background: #f0f0f0; padding: 20px; border-radius: 5px; }
                                        .stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 20px 0; }
                                        .stat-card { background: white; padding: 20px; border-radius: 5px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
                                        .video-list { margin-top: 20px; }
                                        .video-item { background: white; padding: 15px; margin: 10px 0; border-radius: 5px; border-left: 4px solid #007cba; }
                                    </style>
                                </head>
                                <body>
                                    <div class="header">
                                        <h1>YouTube Analytics Report</h1>
                                        <p>Generated on: $(date)</p>
                                        <p>Build Number: ${BUILD_NUMBER}</p>
                                    </div>
                                    
                                    <div class="stats">
                                        <div class="stat-card">
                                            <h3>Total Videos</h3>
                                            <p>$(jq length ${OUTPUT_FILE})</p>
                                        </div>
                                        <div class="stat-card">
                                            <h3>Total Views</h3>
                                            <p>$(jq '[.[].view_count] | add' ${OUTPUT_FILE} | numfmt --grouping)</p>
                                        </div>
                                        <div class="stat-card">
                                            <h3>Total Likes</h3>
                                            <p>$(jq '[.[].like_count] | add' ${OUTPUT_FILE} | numfmt --grouping)</p>
                                        </div>
                                        <div class="stat-card">
                                            <h3>Total Comments</h3>
                                            <p>$(jq '[.[].comment_count] | add' ${OUTPUT_FILE} | numfmt --grouping)</p>
                                        </div>
                                    </div>
                                    
                                    <div class="video-list">
                                        <h2>Top Videos by Views</h2>
                                        $(jq -r 'sort_by(.view_count) | reverse | .[0:10] | .[] | "<div class=\"video-item\"><h4>\(.title)</h4><p>Views: \(.view_count | numfmt --grouping) | Likes: \(.like_count | numfmt --grouping) | Comments: \(.comment_count | numfmt --grouping)</p></div>"' ${OUTPUT_FILE})
                                    </div>
                                </body>
                                </html>
                                EOF
                                
                                echo "HTML report generated: report_${env.BUILD_NUMBER}.html"
                            '''
                        }
                    }
                }
                
                stage('Archive Results') {
                    steps {
                        script {
                            sh '''
                                # Create archive
                                tar -czf "youtube_analytics_${env.BUILD_NUMBER}.tar.gz" \
                                    "${OUTPUT_FILE}" \
                                    "summary.json" \
                                    "report_${env.BUILD_NUMBER}.html"
                                
                                # Upload to artifact storage (example: AWS S3)
                                if [ -n "${AWS_ACCESS_KEY_ID}" ]; then
                                    aws s3 cp "youtube_analytics_${env.BUILD_NUMBER}.tar.gz" \
                                        "s3://${S3_BUCKET}/youtube-analytics/"
                                fi
                            '''
                        }
                    }
                }
            }
            
            post {
                always {
                    script {
                        // Archive artifacts
                        archiveArtifacts artifacts: "*.json,*.html,*.tar.gz", fingerprint: true
                        
                        // Send notification
                        emailext (
                            subject: "YouTube Analytics Report - Build ${env.BUILD_NUMBER}",
                            body: """
                                <h2>YouTube Analytics Collection Complete</h2>
                                <p><strong>Build Number:</strong> ${env.BUILD_NUMBER}</p>
                                <p><strong>Status:</strong> ${env.BUILD_STATUS}</p>
                                <p><strong>Duration:</strong> ${currentBuild.durationString}</p>
                                <p><strong>Artifacts:</strong> <a href="${env.BUILD_URL}artifact/">Download Report</a></p>
                            """,
                            to: "${EMAIL_RECIPIENT}",
                            mimeType: 'text/html'
                        )
                    }
                }
            }
        }
        ```
        
        **2. Prerequisites:**
        - YouTube Data API v3 key
        - Python 3 with required packages
        - Jenkins with Python plugin
        - Optional: AWS S3 for storage
        
        **3. Features:**
        - Comprehensive video data collection
        - View, like, comment analytics
        - HTML report generation
        - Data archiving
        - Automated notifications
        - S3 integration
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Git Version Control
elif selected == "📚 Git Version Control":
    st.markdown('<h2 class="cyber-header">📚 Git Version Control</h2>', unsafe_allow_html=True)
    
    git_task = st.selectbox("Git Task:", [
        "Create Git Repository", "Branch Management", "Fork and Pull Request"
    ])
    
    if git_task == "Create Git Repository":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📁 Create Git Repository and Push to GitHub</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Complete Git Repository Setup:**
        
        **1. Initialize Local Repository**
        ```bash
        # Create new directory
        mkdir my-project
        cd my-project
        
        # Initialize Git repository
        git init
        
        # Check status
        git status
        ```
        
        **2. Create Initial Files**
        ```bash
        # Create README file
        echo "# My Project" > README.md
        echo "This is a sample project for Git demonstration." >> README.md
        
        # Create sample code file
        cat > main.py << 'EOF'
        def hello_world():
            print("Hello, Git World!")
            
        if __name__ == "__main__":
            hello_world()
        EOF
        
        # Create .gitignore
        cat > .gitignore << 'EOF'
        __pycache__/
        *.pyc
        .env
        .DS_Store
        EOF
        ```
        
        **3. First Commit**
        ```bash
        # Add all files
        git add .
        
        # Check staging area
        git status
        
        # Make first commit
        git commit -m "Initial commit: Add project structure and sample code"
        
        # Check commit history
        git log --oneline
        ```
        
        **4. Connect to GitHub**
        ```bash
        # Add remote origin (replace with your repo URL)
        git remote add origin https://github.com/username/my-project.git
        
        # Verify remote
        git remote -v
        
        # Push to GitHub
        git push -u origin main
        ```
        
        **5. Verify on GitHub**
        - Go to your GitHub repository
        - Check if files are uploaded
        - Verify commit history
        - Check repository settings
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif git_task == "Branch Management":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🌿 Git Branch Management and Merging</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Working with Git Branches:**
        
        **1. Create and Switch to Feature Branch**
        ```bash
        # Ensure you're on main branch
        git checkout main
        git pull origin main
        
        # Create and switch to feature branch
        git checkout -b feature1
        
        # Verify current branch
        git branch
        ```
        
        **2. Make Changes in Feature Branch**
        ```bash
        # Edit files
        echo "# New Feature" >> README.md
        echo "def new_feature():" >> main.py
        echo "    print('This is a new feature!')" >> main.py
        
        # Check changes
        git diff
        
        # Stage and commit changes
        git add .
        git commit -m "Add new feature functionality"
        ```
        
        **3. Push Feature Branch to GitHub**
        ```bash
        # Push feature branch
        git push -u origin feature1
        
        # Verify on GitHub
        # Go to GitHub and see the new branch
        ```
        
        **4. Create Pull Request**
        ```bash
        # On GitHub:
        # 1. Go to your repository
        # 2. Click "Compare & pull request" for feature1 branch
        # 3. Write description of changes
        # 4. Click "Create pull request"
        ```
        
        **5. Merge Feature Branch**
        ```bash
        # On GitHub:
        # 1. Review the pull request
        # 2. Click "Merge pull request"
        # 3. Delete the feature branch (optional)
        
        # Update local repository
        git checkout main
        git pull origin main
        
        # Delete local feature branch
        git branch -d feature1
        
        # Delete remote feature branch
        git push origin --delete feature1
        ```
        
        **6. Verify Merge**
        ```bash
        # Check commit history
        git log --oneline --graph
        
        # Verify files
        cat README.md
        cat main.py
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif git_task == "Fork and Pull Request":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🔀 Fork Repository and Create Pull Request</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Contributing to Open Source Projects:**
        
        **1. Fork Repository on GitHub**
        ```bash
        # On GitHub:
        # 1. Go to the repository you want to contribute to
        # 2. Click "Fork" button
        # 3. Choose your account
        # 4. Wait for fork to complete
        ```
        
        **2. Clone Forked Repository**
        ```bash
        # Clone your fork
        git clone https://github.com/your-username/repository-name.git
        cd repository-name
        
        # Add original repository as upstream
        git remote add upstream https://github.com/original-owner/repository-name.git
        
        # Verify remotes
        git remote -v
        ```
        
        **3. Create Feature Branch**
        ```bash
        # Update main branch
        git checkout main
        git pull upstream main
        git push origin main
        
        # Create feature branch
        git checkout -b feature-improvement
        ```
        
        **4. Make Changes and Commit**
        ```bash
        # Make your improvements
        echo "# Improved Documentation" >> README.md
        echo "def improved_function():" >> src/main.py
        echo "    return 'Better implementation'" >> src/main.py
        
        # Stage and commit
        git add .
        git commit -m "Improve documentation and add better function"
        
        # Push to your fork
        git push -u origin feature-improvement
        ```
        
        **5. Create Pull Request**
        ```bash
        # On GitHub:
        # 1. Go to your forked repository
        # 2. Click "Compare & pull request"
        # 3. Select base repository (original)
        # 4. Write detailed description
        # 5. Click "Create pull request"
        ```
        
        **6. Keep Fork Updated**
        ```bash
        # Periodically sync with upstream
        git checkout main
        git pull upstream main
        git push origin main
        
        # Rebase feature branch if needed
        git checkout feature-improvement
        git rebase main
        git push --force-with-lease origin feature-improvement
        ```
        
        **7. Best Practices:**
        - Write clear commit messages
        - Follow project coding standards
        - Test your changes thoroughly
        - Respond to review comments
        - Keep PRs focused and small
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Full Stack Development
elif selected == "🌐 Full Stack Development":
    st.markdown('<h2 class="cyber-header">🌐 Full Stack Development</h2>', unsafe_allow_html=True)
    
    fullstack_task = st.selectbox("Full Stack Task:", [
        "Microphone Access & Speech to Text", "Camera Access & Photo Capture", 
        "Live Camera Streaming", "Video Recording & Instagram Posting", "Google Search Engine",
        "Google Apps Script", "Drag & Drop Interface", "ChatGPT Integration", "Voice ChatGPT", "AI Image Generation"
    ])
    
    if fullstack_task == "Microphone Access & Speech to Text":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🎤 Microphone Access and Speech to Text</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **JavaScript Speech Recognition:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>Speech to Text</title>
        </head>
        <body>
            <button id="startBtn">Start Listening</button>
            <button id="stopBtn">Stop Listening</button>
            <div id="output"></div>
            
            <script>
                const startBtn = document.getElementById('startBtn');
                const stopBtn = document.getElementById('stopBtn');
                const output = document.getElementById('output');
                
                let recognition;
                
                if ('webkitSpeechRecognition' in window) {
                    recognition = new webkitSpeechRecognition();
                    recognition.continuous = true;
                    recognition.interimResults = true;
                    
                    recognition.onresult = (event) => {
                        let finalTranscript = '';
                        let interimTranscript = '';
                        
                        for (let i = event.resultIndex; i < event.results.length; i++) {
                            const transcript = event.results[i][0].transcript;
                            if (event.results[i].isFinal) {
                                finalTranscript += transcript;
                            } else {
                                interimTranscript += transcript;
                            }
                        }
                        
                        output.innerHTML = `<p><strong>Final:</strong> ${finalTranscript}</p>
                                         <p><em>Interim:</em> ${interimTranscript}</p>`;
                    };
                    
                    recognition.onerror = (event) => {
                        console.error('Speech recognition error:', event.error);
                    };
                }
                
                startBtn.onclick = () => recognition.start();
                stopBtn.onclick = () => recognition.stop();
            </script>
        </body>
        </html>
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif fullstack_task == "Camera Access & Photo Capture":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📸 Camera Access and Photo Capture</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **JavaScript Camera Integration:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>Camera Capture</title>
        </head>
        <body>
            <video id="video" autoplay></video>
            <canvas id="canvas" style="display:none;"></canvas>
            <button id="capture">Take Photo</button>
            <img id="photo" alt="Captured photo">
            
            <script>
                const video = document.getElementById('video');
                const canvas = document.getElementById('canvas');
                const captureBtn = document.getElementById('capture');
                const photo = document.getElementById('photo');
                
                navigator.mediaDevices.getUserMedia({ video: true })
                    .then(stream => {
                        video.srcObject = stream;
                    })
                    .catch(err => console.error('Error:', err));
                
                captureBtn.onclick = () => {
                    const context = canvas.getContext('2d');
                    context.drawImage(video, 0, 0, 640, 480);
                    photo.src = canvas.toDataURL('image/png');
                };
            </script>
        </body>
        </html>
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif fullstack_task == "Live Camera Streaming":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">📹 Live Camera Streaming</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **Real-time Camera Streaming:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>Live Stream</title>
        </head>
        <body>
            <video id="video" autoplay muted></video>
            <button id="startStream">Start Stream</button>
            <button id="stopStream">Stop Stream</button>
            
            <script>
                let mediaRecorder;
                let recordedChunks = [];
                
                document.getElementById('startStream').onclick = async () => {
                    const stream = await navigator.mediaDevices.getUserMedia({ 
                        video: true, 
                        audio: true 
                    });
                    
                    document.getElementById('video').srcObject = stream;
                    mediaRecorder = new MediaRecorder(stream);
                    
                    mediaRecorder.ondataavailable = (event) => {
                        if (event.data.size > 0) {
                            recordedChunks.push(event.data);
                        }
                    };
                    
                    mediaRecorder.start();
                };
                
                document.getElementById('stopStream').onclick = () => {
                    if (mediaRecorder) {
                        mediaRecorder.stop();
                        const tracks = document.getElementById('video').srcObject.getTracks();
                        tracks.forEach(track => track.stop());
                    }
                };
            </script>
        </body>
        </html>
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif fullstack_task == "ChatGPT Integration":
        st.markdown('<div class="cyber-card">', unsafe_allow_html=True)
        st.markdown('<h3 class="cyber-subheader">🤖 ChatGPT Integration</h3>', unsafe_allow_html=True)
        
        st.markdown("""
        **JavaScript ChatGPT API Integration:**
        
        ```html
        <!DOCTYPE html>
        <html>
        <head>
            <title>ChatGPT Integration</title>
        </head>
        <body>
            <textarea id="prompt" placeholder="Enter your prompt..."></textarea>
            <button onclick="askChatGPT()">Ask ChatGPT</button>
            <div id="response"></div>
            
            <script>
                async function askChatGPT() {
                    const prompt = document.getElementById('prompt').value;
                    const response = document.getElementById('response');
                    
                    try {
                        const result = await fetch('/api/chatgpt', {
                            method: 'POST',
                            headers: { 'Content-Type': 'application/json' },
                            body: JSON.stringify({ prompt: prompt })
                        });
                        
                        const data = await result.json();
                        response.innerHTML = `<p><strong>Response:</strong> ${data.response}</p>`;
                    } catch (error) {
                        response.innerHTML = `<p style="color: red;">Error: ${error.message}</p>`;
                    }
                }
            </script>
        </body>
        </html>
        ```
        
        **Backend API (Node.js):**
        ```javascript
        const express = require('express');
        const { Configuration, OpenAIApi } = require('openai');
        
        const app = express();
        app.use(express.json());
        
        const configuration = new Configuration({
            apiKey: process.env.OPENAI_API_KEY,
        });
        const openai = new OpenAIApi(configuration);
        
        app.post('/api/chatgpt', async (req, res) => {
            try {
                const completion = await openai.createCompletion({
                    model: "text-davinci-003",
                    prompt: req.body.prompt,
                    max_tokens: 1000,
                });
                
                res.json({ response: completion.data.choices[0].text });
            } catch (error) {
                res.status(500).json({ error: error.message });
            }
        });
        
        app.listen(3000, () => console.log('Server running on port 3000'));
        ```
        """)
        st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown('<p style="text-align: center; font-family: \'Rajdhani\', sans-serif; color: #888;">🚀 Orbix - Advanced Automation Hub | Built with ❤️ by Lovely Sethiya</p>', unsafe_allow_html=True)
