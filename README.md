# 🌦️ MCP Weather Project

## 📌 Overview  
This project is a **Model Context Protocol (MCP)** based application that provides **real-time weather information** using the **AccuWeather API**.  
It has three main parts:  
1. **Weather MCP Server (`weather.py`)** – Fetches weather data from AccuWeather API.  
2. **Chatbot Client (`chatbot.py`)** – Communicates with the MCP server to answer weather queries.  
3. **Streamlit UI (`streamlit_app.py`)** – Provides a simple user interface for interacting with the weather chatbot.

---

## ⚙️ Features  
- 🌍 Get **real-time weather updates** for any city.  
- 🖥️ Built on **Model Context Protocol (MCP)** server-client architecture.  
- 🤖 Chatbot that queries the MCP server for results.  
- 🎨 Streamlit-powered **UI** for end users.  
- 🔑 Secure API key handling with `.env` file.  

---

## 🗂️ Project Structure  
MCP-Weather/
│── weather.py # MCP server (fetches data from AccuWeather API)
│── chatbot.py # Chatbot client (connects with MCP server)
│── streamlit_app.py # Streamlit UI for chatbot
│── requirements.txt # Python dependencies
│── .env # Stores API key (DO NOT COMMIT)
│── README.md # Project documentation

yaml
Copy
Edit

---

## 🔑 Setup Instructions  

### 1. Clone the Repository  
```bash
git clone https://github.com/<your-username>/MCP-Weather.git
cd MCP-Weather
2. Create Virtual Environment
bash
Copy
Edit
python -m venv .venv
source .venv/bin/activate   # for Mac/Linux
.venv\Scripts\activate      # for Windows
3. Install Dependencies
bash
Copy
Edit
pip install -r requirements.txt
4. Add Environment Variables
Create a .env file inside your project folder and add your AccuWeather API Key:

ini
Copy
Edit
ACCUWEATHER_API_KEY=your_api_key_here
⚠️ Important: Never commit your .env file to GitHub.

▶️ How to Run
Start the MCP Weather Server
bash
Copy
Edit
python weather.py
Run the Chatbot
bash
Copy
Edit
python chatbot.py
Launch Streamlit UI
bash
Copy
Edit
streamlit run streamlit_app.py
🧪 Example Usage
User: "What’s the weather in Chennai?"
Bot: "The current temperature in Chennai is 32°C, partly cloudy."

📦 Requirements
Python 3.9+

Streamlit

MCP Framework

Requests

python-dotenv

