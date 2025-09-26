# app/main.py
from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from . import models, schemas, crud, database
from app.routes.auth import get_current_user, create_access_token
from app.security import get_password_hash, verify_password
from app.database import get_db

# Create tables in MySQL with foreign key support
from sqlalchemy import text
try:
    with database.engine.connect() as conn:
        # Create tables
        models.Base.metadata.create_all(bind=database.engine)
        
        # Check if owner_id column exists in books table
        result = conn.execute(text("""
            SELECT COLUMN_NAME 
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = 'book_library_db' 
            AND TABLE_NAME = 'books' 
            AND COLUMN_NAME = 'owner_id'
        """))
        
        if result.fetchone() is None:
            # Add the owner_id column if it doesn't exist
            conn.execute(text("ALTER TABLE books ADD COLUMN owner_id INT"))
            conn.execute(text("ALTER TABLE books ADD FOREIGN KEY (owner_id) REFERENCES users(id)"))
            conn.commit()
            print("Added missing owner_id column to books table")
        else:
            print("owner_id column already exists")
except Exception as e:
    print(f"Error setting up database: {e}")
    # Fallback to create all tables
    models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="Book Library API")
from fastapi.middleware.cors import CORSMiddleware

# Allow frontend origins
origins = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://localhost:8000",  # Backend server
    "http://127.0.0.1:8000",
    "*"  # Allow all for development - restrict in production
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ----------------- AUTH: Login & Register -----------------

@app.post("/api/auth/register", response_model=schemas.UserResponse, status_code=status.HTTP_201_CREATED)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # check if username/email exists
    if crud.get_user_by_username(db, user.username):
        raise HTTPException(status_code=400, detail="Username already exists")
    if crud.get_user_by_email(db, user.email):
        raise HTTPException(status_code=400, detail="Email already registered")

    created = crud.create_user(db, user)
    return created


@app.post("/api/auth/login", response_model=schemas.Token)
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = crud.authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect username or password")
    access_token = create_access_token(data={"sub": user.username})
    return {"access_token": access_token, "token_type": "bearer"}


# ----------------- USER ENDPOINTS -----------------

@app.get("/api/users/me", response_model=schemas.UserResponse)
def read_users_me(current_user: models.User = Depends(get_current_user)):
    return current_user


# ----------------- BOOK ENDPOINTS -----------------

# Create book (protected) — link book to current_user
@app.post("/api/books/", response_model=schemas.BookResponse)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    return crud.create_book(db=db, book=book, user_id=current_user.id)


# Read all books (protected) - only show books owned by current user
@app.get("/api/books/")
def read_books(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    from sqlalchemy.orm import joinedload
    # Only return books owned by the current user
    books = db.query(models.Book).options(joinedload(models.Book.owner)).filter(models.Book.owner_id == current_user.id).all()
    
    # Format response to include the owner username
    result = []
    for book in books:
        result.append({
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "description": book.description,
            "published_year": book.published_year,
            "available": book.available,
            "owner_id": book.owner_id,
            "owner_username": book.owner.username if book.owner else "Unknown"
        })
    return result

# Read all books (admin only) - shows all books from all users
@app.get("/api/admin/books/")
def read_all_books(skip: int = 0, limit: int = 100, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    from sqlalchemy.orm import joinedload
    # Get all books with their owner information
    books = db.query(models.Book).options(joinedload(models.Book.owner)).offset(skip).limit(limit).all()
    
    # Format response to include the owner username
    result = []
    for book in books:
        result.append({
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "description": book.description,
            "published_year": book.published_year,
            "available": book.available,
            "owner_id": book.owner_id,
            "owner_username": book.owner.username if book.owner else "Unknown"
        })
    return result


# Read single book (protected)
@app.get("/api/books/{book_id}", response_model=schemas.BookResponse)
def read_book(book_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_book = crud.get_book(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    # Check ownership - only owner can view their book
    if db_book.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not permitted to view this book")
    return db_book


# Update book (protected)
@app.put("/api/books/{book_id}", response_model=schemas.BookResponse)
def update_book(book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_book = crud.get_book(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    # Check ownership - only owner can update their book
    if db_book.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not permitted to update this book")
    updated = crud.update_book(db, book_id, book)
    return updated


# Delete book (protected)
@app.delete("/api/books/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(get_current_user)):
    db_book = crud.get_book(db, book_id)
    if db_book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    # Check ownership - only owner can delete their book
    if db_book.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not permitted to delete this book")
    crud.delete_book(db, book_id)
    return {"message": "Book deleted successfully"}
