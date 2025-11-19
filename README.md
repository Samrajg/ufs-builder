# UFS-Builder – Project Structure Generator

[![CI/CD Pipeline](https://github.com/your-username/ufs-builder/actions/workflows/ci.yml/badge.svg)](https://github.com/your-username/ufs-builder/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

UFS-Builder is a cross-platform automation tool designed to generate complete project folder structures instantly. Developers often receive large folder recommendations from AI tools or documentation, but must manually create each directory and file. UFS-Builder solves this by converting a text representation of a folder structure into executable commands or ready-to-run scripts for any operating system.

## ✨ Features

-   🚀 **Instant Generation**: Paste your folder structure and get commands immediately.
-   🖥️ **Cross-Platform**: Generate commands for Linux/macOS (Bash), Windows (CMD), and Windows (PowerShell).
-   📦 **Ready-to-Run Scripts**: Download `.sh`, `.bat`, and `.ps1` files to execute with a single click.
-   📱 **Responsive Design**: Works seamlessly on desktops, tablets, and mobile devices.
-   🐳 **Docker Support**: Easy setup and deployment with Docker and Docker Compose.

## 🚀 Quick Start with Docker Compose

The easiest way to run the entire application is with Docker Compose.

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-username/ufs-builder.git
    cd ufs-builder
    ```

2.  **Run the application:**
    ```bash
    docker-compose up --build
    ```

3.  **Open your browser** and navigate to `http://localhost:8080`.

## 🛠️ Local Development Setup

### Backend (Python/Flask)

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate

    # For Windows
    python -m venv venv
    .\venv\Scripts\activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Create a `.env` file** from the example and configure it:
    ```bash
    cp .env.example .env
    ```

5.  **Run the Flask development server:**
    ```bash
    flask run
    ```
    The API will be available at `http://127.0.0.1:5000`.

### Frontend (HTML/CSS/JS)

1.  **Navigate to the frontend directory** (from the project root):
    ```bash
    cd frontend
    ```

2.  **Serve the files.** You can use any simple static server. For example, with Python:
    ```bash
    # If you have Python 3 installed
    python -m http.server 8080
    ```
    Or use the `live-server` VS Code extension.

    Open your browser and navigate to `http://localhost:8080`.

## 📝 How to Use

1.  **Paste** your desired folder structure into the input box.
2.  **Select** your target Operating System.
3.  **Click** "Generate Commands".
4.  **Copy** the commands or **Download** the script file to run locally.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.