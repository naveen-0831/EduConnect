# educonnect - Smart Collaborative Learning Platform

educonnect is a fully-featured online platform aimed at connecting college and university students with similar academic interests, enabling them to construct dynamic study groups, message in real-time, share resources, and receive AI-powered group recommendations.

## Project Structure
```
educonnect/
│
├── app.py                      # Main Flask Backend application
├── database.py                 # Shared MongoDB connection
├── requirements.txt            # Python dependencies
│
├── templates/                  # Jinja2 HTML Templates
│   ├── base.html               # Main base layout template
│   ├── index.html              # Landing page
│   ├── login.html              # Login functionality
│   ├── register.html           # Registration & preferences
│   ├── profile.html            # Profile edit capability
│   ├── dashboard.html          # Student Dashboard
│   ├── groups.html             # Explore all study groups
│   ├── create_group.html       # Group creation wizard
│   └── group_detail.html       # Group workspace (Chat, Resources, Sessions)
│
├── static/
│   ├── css/
│   │   └── style.css           # Custom styling with variables and dark theme
│   └── js/
│       └── script.js           # Frontend interactivity (chats, alerts)
│
├── models/
│   └── recommendation_model.py # ML Recommendation Engine (TF-IDF/Cosine Similarity)
│
└── uploads/                    # Stores uploaded resources (auto-generated)
```

## Setup & Deployment Instructions

Follow these steps to deploy and run the project locally.

### 1. Install Dependencies
Make sure you have Python 3.8+ installed. Navigate to the project directory and install the required modules directly from the `requirements.txt` file.

```bash
cd c:\educonnect
pip install -r requirements.txt
```

### 2. Configure MongoDB and run the application

Set `MONGO_URI` in your local `.env` using your Atlas connection string or a running local MongoDB server. For example, a local server can use `mongodb://127.0.0.1:27017/educonnect`. The database name in the URI takes precedence and defaults to `educonnect` when omitted. Restart Flask after changing the file.

For Atlas, check that the cluster is available, your network resolves DNS SRV records, your IP is allowed and the database user has access to the selected database.

Start Flask from the project folder.

```bash
python app.py
```

### 3. Access the Platform
Once your Flask app is running, typically, it outputs a local address. Open a web browser and navigate to:
[http://127.0.0.1:5001](http://127.0.0.1:5001)

Check [database connectivity](http://127.0.0.1:5001/health/db). HTTP 200 means MongoDB answered a ping. HTTP 503 means the connection is unavailable.

---

## Features Supported
- **Authentication**: Safe hashed passwords and session management.
- **Smart Recs Engine**: Matches user descriptions, topics of interest, and availabilities to group topics and schedules using Scikit-Learn TF-IDF vectorization.
- **Modern UI Framework**: fully custom, variable-driven CSS structure reflecting advanced modern designs.
- **Workspace Tooling**: In-app chatting schemas, file transfer (secure upload handling), and scheduling.
- **AI Assistant**: Global chatbot with Google Search grounding powered by Gemini 1.5, capable of searching the web to answer academic queries and provide study resources.

## Environment Configuration
The AI Chatbot requires a Google Gemini API Key. Reference `.env_template` for setup.
