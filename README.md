# AI DevCamp Session 3 - Multi-Agent & MCP Server Project

Welcome to the **AI DevCamp Session 3** repository! This project demonstrates how to build and orchestrate intelligent, domain-specific AI agents using the Google Agent Development Kit (ADK) and the Model Context Protocol (MCP).

## 🤖 Agents Overview

This repository contains two main agents:

### 1. Health Food Agent (`health_food_agent/`)
A multi-agent health orchestrator designed to act as your personal health and nutrition coach. It uses a custom built MCP Server (`mcp_health_server.py`) and dynamically delegates tasks to three specialized sub-agents:
- **Calorie Agent:** Queries the Open Food Facts API to provide accurate calorie and nutritional information for various foods.
- **Recipe Agent:** Integrates with TheMealDB API to suggest meals and recipes based on ingredients or cuisines you ask for.
- **Step Agent:** Acts as a pedometer tracker, allowing you to add, check, or reset your daily steps.

### 2. Email Agent (`email_agent/`)
A human-centric Gmail assistant designed to help you manage your inbox securely. Powered by the `@shinzolabs/gmail-mcp` community server, it can:
- Read and clearly summarize your emails.
- Draft replies or new emails based on your instructions.
- Ensure safety by *always* seeking your final confirmation before actually sending an email.

---

## 🚀 How to Run and Test the Agents

We use `uv` as our Python package and environment manager, and the ADK Web UI to interact with our agents.

### Step 1: Start the ADK Web UI
Open your terminal in the root of the project and run the following command to start the development server:

```bash
uv run python main.py
```

### Step 2: Access the Interface
Once the server starts, it will output a URL. Open your browser and navigate to:
👉 **http://localhost:8000**

### Step 3: Select Your Agent
1. In the ADK Web UI, look for the agent selector dropdown or sidebar.
2. Choose either **`email_agent`** or **`health_food_agent`** depending on which one you want to test.
3. Start chatting with the agent!

---

## 📸 Demo & Screenshots

### Health Food Agent Demo
![Health Food Agent Chat](assets/health_agent_demo.png)

### Email Agent Demo
![Email Agent Chat](assets/email_agent_demo.png)

---

## 📧 Important: Email Agent Initial Setup

Because the `email_agent` interacts directly with your private Gmail inbox, it requires a one-time security authorization (OAuth2) before it can work. Don't worry, it's straightforward!

### Step 1: Get Google Cloud Credentials
1. Go to the [Google Cloud Console](https://console.cloud.google.com/).
2. Create a new project (or select an existing one).
3. Search for **"Gmail API"** in the top search bar and click **Enable**.
4. Go to **"APIs & Services" > "OAuth consent screen"**. Choose **External**, fill in the required names, and add your own Gmail address under **"Test users"**.
5. Go to **"APIs & Services" > "Credentials"**. Click **+ CREATE CREDENTIALS** and choose **OAuth client ID**.
6. Select **"Desktop app"** as the application type and click Create.
7. Click the **Download JSON** button to download your credentials file.

### Step 2: Authorize the Agent Locally
1. Open your terminal and create a secure folder for your credentials:
   ```bash
   mkdir -p ~/.gmail-mcp
   ```
2. Move the downloaded JSON file into that new folder and rename it to `gcp-oauth.keys.json`. *(For example, if the file is in your Downloads folder):*
   ```bash
   cp ~/Downloads/client_secret*.json ~/.gmail-mcp/gcp-oauth.keys.json
   ```
3. Finally, run the authentication command:
   ```bash
   npx -y @shinzolabs/gmail-mcp auth
   ```
   *This will pop open a web browser asking you to log into your Google account and grant permission. Once you click "Allow", you're all set! Your Email Agent is ready to use.*
