# main.py
from datetime import datetime
from typing import List, Optional, Literal

from fastapi import FastAPI, HTTPException, Depends, Query, status
from pydantic import BaseModel, Field, HttpUrl
from sqlalchemy import Integer, String, Text, DateTime, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker, Session, Mapped, mapped_column
from sqlalchemy.exc import IntegrityError

# Keep main.py next to db.sqlite3
DATABASE_URL = "sqlite:///./db.sqlite3"

# ---------- SQLAlchemy setup ----------
Base = declarative_base()
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},  # required by SQLite when using threads
)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# ---------- SQLAlchemy model (mirrors Django 'products' table) ----------
class Product(Base):
    __tablename__ = "products"  # matches Django: class Meta: db_table = "products"

    product_id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    # Django choices: finished | semi-finished | raw
    category: Mapped[str] = mapped_column(String(20), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    product_image: Mapped[Optional[str]] = mapped_column(String(2000), nullable=True)
    sku: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    # Django choices: mtr | mm | ltr | ml | cm
    unit_of_measure: Mapped[str] = mapped_column(String(5), nullable=False)
    lead_time: Mapped[int] = mapped_column(Integer, nullable=False, default=0)
    created_date: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)
    updated_date: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=datetime.utcnow)

# ---------- Pydantic schemas ----------
Category = Literal["finished", "semi-finished", "raw"]
Unit = Literal["mtr", "mm", "ltr", "ml", "cm"]

class ProductOut(BaseModel):
    product_id: int
    name: str
    category: Category
    description: Optional[str] = None
    product_image: Optional[HttpUrl] = None
    sku: str
    unit_of_measure: Unit
    lead_time: int
    created_date: datetime
    updated_date: datetime

    class Config:
        from_attributes = True  # (Pydantic v2) enables ORM -> schema

class ProductCreate(BaseModel):
    name: str = Field(..., max_length=255)
    category: Category
    description: Optional[str] = None
    product_image: Optional[HttpUrl] = None
    sku: str = Field(..., max_length=100)
    unit_of_measure: Unit
    lead_time: int = Field(..., ge=0, le=999)

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=255)
    category: Optional[Category] = None
    description: Optional[str] = None
    product_image: Optional[HttpUrl] = None
    sku: Optional[str] = Field(None, max_length=100)
    unit_of_measure: Optional[Unit] = None
    lead_time: Optional[int] = Field(None, ge=0, le=999)

# ---------- FastAPI app ----------
app = FastAPI(title="Vibeosys Products API (FastAPI)")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/", tags=["health"])
def health():
    return {"status": "ok", "service": "Vibeosys Products API (FastAPI)"}

# GET /product/list?page=N&size=S
@app.get("/product/list", response_model=List[ProductOut], tags=["products"])
def product_list(
    page: int = Query(1, ge=1),
    size: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    offset = (page - 1) * size
    items = db.query(Product).order_by(Product.product_id).offset(offset).limit(size).all()
    return items

# GET /product/{pid}/info
@app.get("/product/{pid}/info", response_model=ProductOut, tags=["products"])
def product_info(pid: int, db: Session = Depends(get_db)):
    product = db.get(Product, pid)
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Product not found")
    return product

# POST /product/add
@app.post("/product/add", response_model=ProductOut, status_code=status.HTTP_201_CREATED, tags=["products"])
def product_add(payload: ProductCreate, db: Session = Depends(get_db)):
    prod = Product(
        name=payload.name,
        category=payload.category,
        description=payload.description,
        product_image=str(payload.product_image) if payload.product_image else None,
        sku=payload.sku,
        unit_of_measure=payload.unit_of_measure,
        lead_time=payload.lead_time,
        created_date=datetime.utcnow(),
        updated_date=datetime.utcnow(),
    )
    db.add(prod)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="SKU must be unique")
    db.refresh(prod)
    return prod

# PUT /product/{pid}/update
@app.put("/product/{pid}/update", response_model=ProductOut, tags=["products"])
def product_update(pid: int, payload: ProductUpdate, db: Session = Depends(get_db)):
    prod = db.get(Product, pid)
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")

    for field, value in payload.model_dump(exclude_unset=True).items():
        if field == "product_image" and value is not None:
            value = str(value)  # store as string in DB
        setattr(prod, field, value)

    prod.updated_date = datetime.utcnow()

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="SKU must be unique")
    db.refresh(prod)
    return prod

# Create the table if it doesn't exist (safe no-op if already there)
Base.metadata.create_all(bind=engine)
