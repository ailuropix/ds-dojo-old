import urllib.parse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# 1. Your actual password with the @ symbol
raw_password = "Pooja@123" 

# 2. Encode the password (this turns @ into %40)
safe_password = urllib.parse.quote_plus(raw_password)

# 3. Plug it into the URL
SQLALCHEMY_DATABASE_URL = f"postgresql://postgres:{safe_password}@localhost:5432/dojo_db"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
# ... rest of your code remains the same

# 3. Create a Session (This is how your API 'talks' to the DB)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 4. Create a Base class for your Models (Blueprints)
Base = declarative_base()

# 5. Dependency to get the DB session for each API request
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()