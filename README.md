# Mashup Generator Web App

This project is a Python and Flask based web application that generates a music mashup by downloading YouTube songs of a selected singer, trimming audio clips, and merging them into a single playable track.

The project was developed as part of an academic assignment and is divided into two main components: a command-line mashup generator and a web interface.

---

## Project Overview

The system allows users to:

- Download songs of a selected singer from YouTube
- Convert videos into audio format
- Trim a fixed duration from each clip
- Merge clips into one mashup track
- Play the mashup directly in the browser
- Download the mashup as a ZIP file

---

## Part 1 — Command Line Mashup Generator

### Description

Part 1 is a Python command-line program that generates a mashup using YouTube audio.

### Features

- Downloads multiple YouTube videos of a given singer
- Converts videos to MP3 format
- Extracts a fixed duration from each audio clip
- Combines all clips into a single mashup
- Includes input validation and error handling

### Usage

Run from the terminal:

```bash
python <rollnumber>.py "<Singer Name>" <NumberOfVideos> <DurationSeconds> <OutputFile>
```

Example:

```bash
python 102303077.py "Arijit Singh" 12 25 mashup.mp3
```

### Validation Rules

- Number of videos must be greater than 10
- Duration must be greater than 20 seconds
- The program handles runtime exceptions gracefully

---

## Part 2 — Flask Web Application

### Description

Part 2 provides a Flask-based web interface that allows users to generate mashups through a browser.

### Features

- Simple web interface for user input
- Integration with the command-line mashup script
- Built-in audio player for preview
- Downloadable ZIP file of the mashup
- Input validation on the backend

### Workflow

1. The user enters the singer name, number of videos, and duration
2. The Flask backend runs the mashup script
3. The mashup audio file is generated
4. The user can play or download the result

---

## Technologies Used

- Python
- Flask
- yt-dlp
- MoviePy
- Pydub
- FFmpeg
- HTML and CSS

---

## Project Structure

```
.
├── app.py              # Flask web application
├── 102303077.py        # Command-line mashup script
├── requirements.txt    # Python dependencies
├── Procfile            # Deployment configuration
├── .gitignore
```

---

## Running the Project Locally

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the Flask application

```bash
python app.py
```

### Open in browser

```
http://127.0.0.1:5000
```

---

## Important Notes

- FFmpeg must be installed on the system
- An active internet connection is required
- Mashup generation may take a few minutes depending on download speed

---

## Author

Tanya Mediratta

---

## License

This project is intended for academic and educational purposes.
