import uuid
from datetime import datetime
from sqlalchemy import Column, String, Float, DateTime, Enum, ForeignKey, CheckConstraint, Integer
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(String(50), primary_key=True) # e.g. NB-000000001
    email = Column(String(255), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=True) # Can be null if Google OAuth used
    role = Column(String(50), default="customer")
    customer_id = Column(String(50), unique=True)
    audit_id = Column(String(50), unique=True)
    referral_code = Column(String(20), unique=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    wallet = relationship("Wallet", back_populates="user", uselist=False)

class Wallet(Base):
    __tablename__ = "user_wallets"
    
    wallet_id = Column(String(50), primary_key=True)
    user_id = Column(String(50), ForeignKey("users.id"), unique=True, nullable=False)
    balance_ngn = Column(Float, nullable=False, default=0.0)
    balance_usd = Column(Float, nullable=False, default=0.0)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    user = relationship("User", back_populates="wallet")
    transactions = relationship("WalletTransaction", back_populates="wallet")
    
    __table_args__ = (
        CheckConstraint('balance_ngn >= 0', name='check_balance_ngn_positive'),
        CheckConstraint('balance_usd >= 0', name='check_balance_usd_positive'),
    )

class WalletTransaction(Base):
    __tablename__ = "wallet_transactions"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    transaction_id = Column(String(100), unique=True, nullable=False) # e.g. Paystack ref
    wallet_id = Column(String(50), ForeignKey("user_wallets.wallet_id"), nullable=False)
    amount_ngn = Column(Float, nullable=False)
    amount_usd = Column(Float, nullable=False)
    exchange_rate = Column(Float, nullable=False)
    gateway = Column(String(50), nullable=False)
    type = Column(String(50), nullable=False) # deposit, deduction, refund
    status = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    wallet = relationship("Wallet", back_populates="transactions")
