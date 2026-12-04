# 🌦️ Live Weather App Using Python & OpenWeather API

**Developed by: Spoorti Asuti**

## 📌 Project Overview

The Live Weather App is a Python-based application that retrieves real-time weather information for different cities using the OpenWeather public API.

This project demonstrates how Python can connect to real-world cloud APIs, retrieve JSON data, process the response, and display useful weather information through a command-line interface (CLI).

Users can enter a city name and view its current temperature, feels-like temperature, humidity, weather conditions, and a short weather forecast.

## 🎯 Project Objectives

- Learn REST API integration using Python.
- Fetch live weather information from OpenWeather.
- Understand JSON response parsing.
- Use API keys securely.
- Handle API errors and invalid city names.
- Display weather information in a clean CLI format.

## 🛠️ Technologies Used

| Technology      | Purpose                             |
| --------------- | ----------------------------------- |
| Python 3.15     | Application development             |
| Requests        | REST API communication              |
| OpenWeather API | Live weather information            |
| JSON            | Weather response processing         |
| python-dotenv   | Secure API key management           |
| PowerShell      | Running and testing the application |

## ✨ Features

1. **Live Temperature:** Displays the current city temperature in Celsius.
2. **Feels-like Temperature:** Shows the perceived temperature.
3. **Humidity:** Displays humidity percentage.
4. **Weather Conditions:** Shows conditions such as clear sky, overcast clouds, and broken clouds.
5. **Weather Forecast:** Displays a short forecast for upcoming days.
6. **Multiple Cities:** Supports different city names, such as Belagavi and Badami.
7. **Error Handling:** Handles invalid API keys, unknown cities, connection errors, and timeouts.
8. **API Key Security:** Stores the API key in a `.env` file instead of hardcoding it.
9. **Response Caching:** Caches successful responses for 10 minutes to reduce repeated API requests.

## 📁 Project Structure

```text
Weather-App/
│
├── app.py
│   └── Main Python application
│
├── requirements.txt
│   └── Required Python libraries
│
├── .env
│   └── Private OpenWeather API key
│
├── .env.example
│   └── Example API configuration
│
├── .gitignore
│   └── Prevents sensitive files from being uploaded
│
├── README.md
│   └── Project documentation
│
└── screenshots/
    └── Weather application output
```

**Note:** The `.env` file is private and must never be uploaded to GitHub.

## ⚙️ Installation and Setup

### Step 1: Install Python

Install Python on your computer if it is not already installed.

### Step 2: Download the project

Download or clone the project repository and extract the files.

### Step 3: Open the project folder

Open PowerShell inside the `Weather-App` directory.

### Step 4: Install dependencies

Run:

```powershell
python -m pip install -r requirements.txt
```

### Step 5: Get an OpenWeather API key

1. Visit https://openweathermap.org/
2. Create an account.
3. Open the API Keys section.
4. Generate a new API key.
5. Wait for activation if the key is newly created.

### Step 6: Configure the API key

Create a `.env` file in the project folder.

Add:

```text
OPENWEATHER_API_KEY=your_actual_api_key
```

Replace the example value with your own API key.

### Step 7: Run the application

Execute:

```powershell
python app.py
```

### Step 8: Enter a city name

For example:

```text
Welcome to the Live Weather App
Enter 'q' to quit.

Enter city name: Belagavi
```

The application fetches and displays the weather information.

Enter `q` to exit the application.

## 🌐 API Integration

This project uses two OpenWeather API endpoints.

**1. Current Weather API**

```text
https://api.openweathermap.org/data/2.5/weather
```

Retrieves:

- Current temperature
- Feels-like temperature
- Humidity
- Weather description
- City and country information

**2. 5-Day Forecast API**

```text
https://api.openweathermap.org/data/2.5/forecast
```

Retrieves forecast information in three-hour intervals.

The application selects suitable entries to display a short daily forecast.

The API uses:

```python
units = "metric"
```

This ensures that temperatures are displayed in Celsius.

## 📊 Sample Testing Results

The application was successfully executed and tested with the following cities:

### Test 1: Belagavi

```text
WEATHER FOR Belagavi, IN

Temperature : 23.79 °C
Feels like  : 23.45 °C
Humidity    : 47%
Conditions  : Overcast Clouds

SHORT FORECAST

2026-12-04: 23.79 °C, Overcast Clouds
2026-12-05: 28.66 °C, Clear Sky
2026-12-06: 28.42 °C, Broken Clouds
```

### Test 2: Badami

```text
WEATHER FOR Bādāmi, IN

Temperature : 23.54 °C
Feels like  : 23.36 °C
Humidity    : 54%
Conditions  : Broken Clouds

SHORT FORECAST

2026-12-04: 23.54 °C, Broken Clouds
2026-12-05: 29.42 °C, Few Clouds
2026-12-06: 29.55 °C, Scattered Clouds
```

_Note: These are actual results from the project's test run. Weather values change according to live conditions._

## 🔐 API Key Security

The API key is protected using the following practices:

- Stored in a local `.env` file.
- Loaded using the `python-dotenv` library.
- Excluded from GitHub using `.gitignore`.
- Not hardcoded into the Python source code.
- Only a placeholder is shared through `.env.example`.

Never upload your actual API key to a public repository.

## ⚠️ Error Handling

The application handles:

- Invalid API keys (HTTP 401).
- Unknown city names (HTTP 404).
- Internet connection problems.
- Request timeouts.
- Other HTTP errors.
- Unexpected JSON responses.

## 🎓 Learning Outcomes

Through this project, I learned:

- How to integrate external REST APIs with Python.
- How to send HTTP GET requests using `requests`.
- How to parse JSON data and access nested fields.
- How to manage API keys securely using environment variables.
- How to handle errors in real-world API communication.
- How to build a practical command-line application.

## 🚀 Future Improvements

- Develop a graphical user interface using Tkinter.
- Add weather icons.
- Display sunrise and sunset times.
- Add a weekly forecast display.
- Improve the application with charts and weather statistics.

## 👩‍💻 Developer Information

**Name:** Spoorti Asuti

**Project:** Weather App with Live OpenWeather API

**Programming Language:** Python

**Project Type:** Capstone Project

**Project Domain:** API Integration and Cloud Computing

---

**Thank you for exploring my project!**
