# Book Library Application

A full-stack book library application with FastAPI backend and multiple frontend options (React and Streamlit).

## Features

### Backend (FastAPI)
- User authentication with JWT tokens
- CRUD operations for books
- MySQL database integration
- Password hashing with bcrypt
- CORS support

### Frontend (React)
- User authentication (login/register)
- Dashboard with book statistics
- View all books in the library
- Add new books to the library
- Responsive design

### Frontend (Streamlit)
- User authentication (login/signup)
- View all books in the library
- Add new books to the library
- Simple and intuitive interface

## Prerequisites

- Python 3.8+
- Node.js 14+
- MySQL database

## Project Structure

```
.
├── app/                 # FastAPI backend
│   ├── main.py         # Main application file
│   ├── models.py       # Database models
│   ├── schemas.py      # Pydantic schemas
│   ├── database.py     # Database configuration
│   ├── crud.py         # CRUD operations
│   ├── auth.py         # Authentication functions
│   ├── security.py     # Security functions
│   └── routes/         # API routes
├── frontend/           # React frontend
│   ├── src/            # Source code
│   ├── package.json    # Dependencies
│   └── vite.config.js  # Vite configuration
├── streamlit_frontend/ # Streamlit frontend
│   ├── app.py          # Main Streamlit application
│   └── README.md       # Streamlit frontend documentation
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Backend Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   ```bash
   # On Windows
   venv\Scripts\activate
   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Update the database configuration in `app/database.py` with your MySQL credentials

5. Run the backend server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Frontend Setup

### React Frontend

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node dependencies:
   ```bash
   npm install
   ```

3. Start the frontend development server:
   ```bash
   npm run dev
   ```

### Streamlit Frontend

1. Make sure you're in the project root directory

2. Install Python dependencies (if not already done):
   ```bash
   pip install -r requirements.txt
   ```

3. Run the Streamlit application:
   ```bash
   streamlit run frontend/app.py
   ```

## Usage

### React Frontend

1. Start both the backend and frontend servers
2. Open your browser and go to http://localhost:3000
3. Register for a new account or log in with existing credentials:
   - Username: Latish, Password: test123 (existing user)
   - Or create a new account
4. After logging in, you'll be redirected to the dashboard
5. From the dashboard, you can:
   - View book statistics
   - See all books in the library
   - Add new books using the "Add Book" button

### Streamlit Frontend

1. Start the backend server
2. Run the Streamlit frontend:
   ```bash
   streamlit run frontend/app.py
   ```
3. Open your browser to the URL provided by Streamlit (usually http://localhost:8501)
4. Sign up for a new account or log in with existing credentials
5. Once logged in, you can:
   - View all books in the library
   - Add new books to the library
6. Use the logout button in the sidebar to securely log out

## API Endpoints

### Authentication
- POST `/signup` - Register a new user
- POST `/token` - Login and get JWT token

### Users
- GET `/users/me` - Get current user info

### Books
- GET `/books/` - Get all books
- POST `/books/` - Create a new book
- GET `/books/{id}` - Get a specific book
- PUT `/books/{id}` - Update a book
- DELETE `/books/{id}` - Delete a book

## Database Schema

### Users Table
- id (int, primary key)
- username (varchar, unique)
- email (varchar, unique)
- hashed_password (varchar)

### Books Table
- id (int, primary key)
- title (varchar)
- author (varchar)
- description (varchar, optional)
- published_year (int, optional)
- available (boolean, default true)
- owner_id (foreign key to users.id)