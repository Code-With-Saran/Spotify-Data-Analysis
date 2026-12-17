# Spotify Track Metadata Extractor & MySQL Data Pipeline

An end-to-end Python and SQL data engineering project that extracts track metadata from Spotify URLs using Regex and the Spotify Web API (`spotipy`), exports the data to CSV, visualizes track metrics with Matplotlib, and automates single and batch ingestion into a MySQL database.

---

## Project Architecture & Files

| File | Description |
| :--- | :--- |
| **`2_spotify.py`** | Extracts a single track ID via Regex, fetches metadata (`name`, `artist`, `album`, `popularity`, `duration`), saves it to `sptify_track_data.csv`, and plots a Matplotlib bar chart. |
| **`spotify_mysql_single.py`** | Connects to a local MySQL database (`spotify_db`) and inserts metadata for a single Spotify track URL into the `spotify_tracks` table. |
| **`4_spotify_batch.py`** | Reads multiple track URLs from `4_track_urls.txt`, parses each URL in a loop with exception handling, and batch-inserts records into MySQL. |
| **`4_track_urls.txt`** | Input text file containing Spotify track URLs for automated batch processing. |

---

## Tech Stack
* **Language:** Python 3.x
* **API & Parsing:** `spotipy`, `re` (Regular Expressions)
* **Data Processing & Visualization:** `pandas`, `matplotlib`
* **Database:** MySQL (`mysql-connector-python`)

---

## Database Setup (MySQL)

Before running the database ingestion scripts, create the database and table in MySQL:

```sql
CREATE DATABASE IF NOT EXISTS spotify_db;
USE spotify_db;

CREATE TABLE IF NOT EXISTS spotify_tracks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    track_name VARCHAR(255),
    artist VARCHAR(255),
    album VARCHAR(255),
    popularity INT,
    duration_minutes FLOAT
);
```

---

## Installation & Usage

1. **Install required Python libraries:**
   ```bash
   pip install spotipy pandas matplotlib mysql-connector-python
   ```

2. **Configure Credentials:**
   * Add your Spotify Developer `client_id` and `client_secret` in the Python scripts *(Note: Spotify Web API requires an active Spotify Premium developer account)*.
   * Update `db_config` with your MySQL `host`, `user`, and `password`.

3. **Run the Scripts:**
   * **CSV Export & Visualization:**
     ```bash
     python 2_spotify.py
     ```
   * **Batch Load URLs into MySQL:**
     ```bash
     python 4_spotify_batch.py
     ```
