# Google Cloud Next Summit 2026 - Conference Schedule App

A modern, dynamic 1-day technical conference informational web application dedicated to Google Cloud Technologies. 
This application features a fully responsive, glassmorphism UI to deliver a premium user experience while browsing the conference itinerary.

## 🌟 Features

- **Dynamic Schedule:** View the full 1-day schedule including 10 distinct technical talks, panels, and a lunch break.
- **Smart Filtering & Search:**
  - Instantly search for talks by title, speaker name, or category.
  - Filter the itinerary using a dropdown menu of available categories.
  - *New:* Native backend filtering handles querying securely and efficiently via REST APIs.
- **Detailed Speaker Info:** See speaker names, avatars (initials), and external LinkedIn profiles.
- **Premium UI/UX:** Built with a stunning dark theme, dynamic CSS background blobs, glassmorphism cards, and smooth CSS animations.
- **Responsive Design:** Optimized for both desktop and mobile devices.

## 🛠️ Tech Stack

- **Backend:** Python 3, Flask
- **Frontend:** Vanilla HTML5, CSS3, JavaScript (ES6)
- **Design Elements:** Google Fonts (`Outfit` for headings, `Inter` for body), custom SVG icons

## 📁 Project Structure

```text
crystal-apogee/
├── app.py                 # Main Flask application and API route definitions
├── data.py                # Database mock containing schedule and speaker information
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
├── static/
│   ├── css/
│   │   └── style.css      # Application styling and animations
│   └── js/
│       └── main.js        # Frontend logic for fetching data and rendering the UI
└── templates/
    └── index.html         # Main HTML template for the application
```

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8 or higher installed on your system.
- `pip` (Python package installer).

### 1. Navigate to the Project Directory
Ensure you are in the root directory of the project (`crystal-apogee`).

### 2. (Optional) Create a Virtual Environment
It is recommended to use a virtual environment to manage dependencies:
```bash
python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### 3. Install Dependencies
Install Flask and other required packages backwards-compatible with standard Python installations:
```bash
pip install -r requirements.txt
```

### 4. Run the Application
Start the Flask development server:
```bash
python app.py
```
*Note: The server will run in debug mode by default.*

### 5. Access the Web App
Open your favorite web browser and navigate to:  
👉 **`http://127.0.0.1:5000`**

## 📡 API Endpoints

The backend exposes the following REST API endpoints:

- `GET /api/schedule`
  - Fetches the enriched schedule.
  - **Query Parameters:**
    - `q` (optional): Search string to filter by title, speaker, or category.
    - `category` (optional): Exact category name to filter by.
  - **Returns:** JSON object containing the `schedule` array.

- `GET /api/categories`
  - Fetches an aggregated, deduplicated list of all available categories.
  - **Returns:** JSON object containing the `categories` array.

## 🎨 Customizing the App

- **Add/Edit Talks:** Open `data.py` and modify the `get_schedule()` list.
- **Update Speakers:** In `data.py`, alter the `get_speakers()` dictionary to add new speakers and LinkedIn URLs.
- **Theme Changes:** Modify `static/css/style.css` to tweak colors (such as `--primary` or `--accent`), blob shapes, and glassmorphism properties.

---
*Built for the 2026 Google Cloud Technical Conference.*
