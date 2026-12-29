# URL Shortener

A simple URL shortening service built using Python, FastAPI, SQLAlchemy and MySQL.

## Features

- Shorten long URLs into unique, randomly generated short codes.
- Redirect users to their original URLs.
- Validate submitted URLs using Pydantic.
- Store URL mappings in a MySQL database.
- Handle requests for unknown short codes.

## Tech Stack

- **Language:** Python
- **Backend:** FastAPI
- **Database:** MySQL
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Server:** Uvicorn

## Installation and Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd url_short
```

### 2. Create a virtual environment

```bash
py -m venv venv
```

Activate it:

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Linux/macOS:**
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your MySQL credentials:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=url_shortener
```

### 5. Create the database

Create a MySQL database named `url_shortener`.

The application will create the required table when it starts.

## Running the Application

Start the FastAPI development server:

```bash
py -m uvicorn app.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check if the API is running |
| GET | `/about` | Get project information |
| POST | `/shorten` | Shorten a URL |
| GET | `/{short_code}` | Redirect to the original URL |

### Example Request

Send a POST request to `/shorten` with:

```json
{
  "original_url": "https://www.youtube.com/"
}
```

### Example Response

```json
{
  "short_code": "aB12xZ",
  "short_url": "http://localhost:8000/aB12xZ",
  "original_url": "https://www.youtube.com/"
}
```

The generated short URL redirects to the original destination.

## Project Structure

```text
url_short/
│
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

### Future Improvements

- Build a frontend interface.
- Add custom short URLs.
- Implement URL expiration.
- Add user authentication.
- Track link visits and analytics.
- Deploy the application publicly.