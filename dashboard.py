import streamlit as st
import speech_recognition as sr
import time
import os
from dotenv import load_dotenv

# Import your core modules
from core.command_parser import get_cisco_command
from core.network_ssh import execute_network_command

# Load environment variables
load_dotenv()

# --- Page Configuration ---
st.set_page_config(
    page_title="V-NAS Command Center",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Custom CSS for Terminal Look ---
st.markdown("""
    <style>
    .terminal-font {
        font-family: 'Courier New', Courier, monospace;
        background-color: #1E1E1E;
        color: #00FF00;
        padding: 15px;
        border-radius: 5px;
        white-space: pre-wrap;
    }
    </style>
""", unsafe_allow_html=True)

# --- Sidebar Configuration ---
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/voice-recognition.png", width=80)
    st.title("V-NAS Config")
    st.markdown("Voice-Activated Network Automation System")
    st.divider()
    
    st.subheader("Target Network Device")
    target_ip = os.getenv("ROUTER_IP", "Not Configured")
    st.info(f"**IP Address:** {target_ip}")
    st.info(f"**Protocol:** SSHv2")
    
    st.divider()
    st.caption("PBL Project - Computer Networks")

# --- Main Dashboard Area ---
st.title("🎙️ V-NAS Active Dashboard")
st.write("Click the microphone button below and speak your network command.")

# Initialize session state variables to hold data between button clicks
if "transcript" not in st.session_state:
    st.session_state.transcript = "Waiting for voice input..."
if "cli_command" not in st.session_state:
    st.session_state.cli_command = "N/A"
if "router_output" not in st.session_state:
    st.session_state.router_output = "No data fetched yet."

def listen_and_process():
    """Captures audio, processes it, and updates the UI."""
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        # Update UI to show it's listening
        with st.spinner("Calibrating mic & Listening... Please speak now."):
            recognizer.adjust_for_ambient_noise(source, duration=1)
            try:
                # Listen for up to 5 seconds before giving up
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=15)
                
                # Convert to text
                text = recognizer.recognize_google(audio).lower()
                st.session_state.transcript = text
                
                # Parse the command
                command, response_msg = get_cisco_command(text)
                
                if command:
                    st.session_state.cli_command = command
                    st.toast(response_msg, icon="✅")
                    
                    # Execute on the network
                    st.session_state.router_output = execute_network_command(command)
                else:
                    st.session_state.cli_command = "UNRECOGNIZED"
                    st.session_state.router_output = response_msg
                    st.toast("Command not recognized.", icon="❌")
                    
            except sr.WaitTimeoutError:
                st.session_state.transcript = "Error: Listening timed out."
            except sr.UnknownValueError:
                st.session_state.transcript = "Error: Could not understand audio."
            except Exception as e:
                st.session_state.transcript = f"Error: {str(e)}"

# --- Control Panel ---
col1, col2 = st.columns([1, 3])

with col1:
    st.button("🔴 START LISTENING", on_click=listen_and_process, use_container_width=True, type="primary")

with col2:
    st.metric(label="Recognized Voice Input", value=st.session_state.transcript)

st.divider()

# --- Results Area ---
col3, col4 = st.columns([1, 2])

with col3:
    st.subheader("Translated Logic")
    st.info("The AI parsed your English into the following Cisco IOS command:")
    st.code(st.session_state.cli_command, language="bash")

with col4:
    st.subheader("Router Terminal Output")
    # Display the raw network output using our custom green terminal CSS
    st.markdown(f'<div class="terminal-font">{st.session_state.router_output}</div>', unsafe_allow_html=True)