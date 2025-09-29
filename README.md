# Places Grid Search Application

A minimal web application to search for places using Google Maps API and n8n webhook integration.

## Project Structure

```
project/
├── main.py              # FastAPI backend
├── index.html           # Frontend UI
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Environment Variable

**Option A: Using .env file (Recommended)**

1. Copy the example environment file:
```bash
cp .env.example .env
```

2. Edit `.env` and add your Google Maps API key:
```
GOOGLE_MAPS_API_KEY=your_actual_api_key_here
```

**Option B: Set environment variable manually**

Set your Google Maps API key as an environment variable:

**Linux/Mac:**
```bash
export GOOGLE_MAPS_API_KEY="your_api_key_here"
```

**Windows (Command Prompt):**
```cmd
set GOOGLE_MAPS_API_KEY=your_api_key_here
```

**Windows (PowerShell):**
```powershell
$env:GOOGLE_MAPS_API_KEY="your_api_key_here"
```

### 3. Run the Backend

```bash
python main.py
```

The API will start at `http://localhost:8000`

### 4. Open the Frontend

Open `index.html` in your web browser. The application will connect to the FastAPI backend.

## Usage

1. **Enter City**: Type the city name you want to search
2. **Enter Keyword**: Type a search keyword
3. **Optional Fields**: Click the pencil icon to unlock and modify:
   - Radius (meters)
   - Overlap
   - Included Types (multi-select dropdown)
   - Max Tiles
4. **Submit**: Click "Search Places" button
5. **View Results**: After processing, you'll see a preview of the first 60 lines
6. **Download**: Click "Download CSV" to save the full results

## Features

- Dark themed UI
- Locked fields with unlock functionality
- Multi-select dropdown for place types organized by categories
- Loading state during processing
- CSV preview (60 lines)
- CSV download option
- Error handling

## API Endpoints

### POST `/api/search`

Submits a search request to the n8n webhook.

**Request Body:**
```json
{
  "city": "Delhi",
  "keyword": "temple",
  "radiusMeters": 3000,
  "overlap": 0.6,
  "included_types": ["hindu_temple"],
  "maxTiles": 150
}
```

**Response:** CSV file

## Notes

- The API key is stored in environment variables and never exposed to the frontend
- The application waits for the webhook to complete before showing results
- All locked fields have default values that can be modified by unlocking them

## Deploying with GitHub Secrets

When deploying to a platform like GitHub Actions, Heroku, or other cloud services:

1. Add `GOOGLE_MAPS_API_KEY` as a secret in your GitHub repository settings
2. Configure your deployment platform to use this secret as an environment variable
3. The FastAPI backend will automatically read it from the environment

For GitHub Actions, you can access secrets in your workflow:
```yaml
env:
  GOOGLE_MAPS_API_KEY: ${{ secrets.GOOGLE_MAPS_API_KEY }}
```