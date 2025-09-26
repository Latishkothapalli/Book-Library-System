# Book Library System

A full-stack web application for managing a personal book library with user authentication, built using FastAPI (backend) and React (frontend).

## Features

- User Registration and Login
- JWT Token-based Authentication
- Add, View, Update, and Delete Books
- Book Search Functionality
- Responsive UI with Tailwind CSS

## Technologies Used

### Backend
- **FastAPI**: Modern, fast (high-performance) web framework for building APIs with Python 3.7+
- **SQLite**: Lightweight database for storing user and book information
- **SQLAlchemy**: SQL toolkit and Object-Relational Mapping (ORM) library for Python
- **Pydantic**: Data validation and settings management using Python type annotations
- **Passlib**: Password hashing library
- **python-jose**: JavaScript Object Signing and Encryption implementation in Python
- **python-multipart**: Handling multipart/form-data requests
- **python-dotenv**: Loading environment variables from .env files

### Frontend
- **React**: JavaScript library for building user interfaces
- **Vite**: Next-generation frontend tooling
- **React Router**: Declarative routing for React
- **Axios**: Promise-based HTTP client
- **Tailwind CSS**: Utility-first CSS framework
- **Heroicons**: Beautiful hand-crafted SVG icons

## Project Structure

```
book-library-fastapi/
├── app/                 # Backend FastAPI application
│   ├── __init__.py
│   ├── main.py         # Application entry point
│   ├── models.py       # Database models
│   ├── schemas.py      # Pydantic schemas
│   ├── crud.py         # CRUD operations
│   ├── database.py     # Database configuration
│   ├── config.py       # Configuration settings
│   ├── security.py     # Security utilities
│   └── routes/
│       ├── __init__.py
│       └── auth.py     # Authentication routes
├── frontend/           # Frontend React application
│   ├── index.html
│   ├── src/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   ├── index.css
│   │   ├── components/
│   │   │   ├── Login.jsx
│   │   │   ├── Signup.jsx
│   │   │   ├── Dashboard.jsx
│   │   │   └── MyBooks.jsx
│   │   └── context/
│   │       └── AuthContext.jsx
│   ├── tailwind.config.js
│   ├── postcss.config.js
│   ├── vite.config.js
│   └── package.json
├── .env                # Environment variables
├── requirements.txt    # Python dependencies
└── books.db            # SQLite database file
```

## Setup Instructions

### Prerequisites
- Python 3.7+
- Node.js 14+
- npm or yarn

### Backend Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd book-library-fastapi
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the root directory with the following content:
   ```env
   SECRET_KEY=your-secret-key-here
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

6. Run the FastAPI server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install Node dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

## API Endpoints

### Authentication
- `POST /auth/signup` - Register a new user
- `POST /auth/login` - Login and receive access token

### Books
- `GET /books/` - Get all books for the authenticated user
- `POST /books/` - Add a new book
- `PUT /books/{book_id}` - Update an existing book
- `DELETE /books/{book_id}` - Delete a book
- `GET /books/search` - Search books by title, author, or ISBN

## Database Schema

The application uses SQLite with two main tables:

1. **Users Table**:
   - id (INTEGER, PRIMARY KEY)
   - username (VARCHAR, UNIQUE)
   - email (VARCHAR, UNIQUE)
   - hashed_password (VARCHAR)

2. **Books Table**:
   - id (INTEGER, PRIMARY KEY)
   - title (VARCHAR)
   - author (VARCHAR)
   - isbn (VARCHAR)
   - publication_year (INTEGER)
   - user_id (INTEGER, FOREIGN KEY referencing Users.id)

## Usage

1. Start both the backend and frontend servers as described in the setup instructions
2. Open your browser and navigate to `http://localhost:5173`
3. Register a new account or login with existing credentials
4. Add books to your library using the "Add Book" form
5. View, search, update, or delete books in your library

## License

This project is licensed under the MIT License - see the LICENSE file for details.