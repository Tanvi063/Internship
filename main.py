from fastapi import FastAPI, Request, Form, Depends, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from models import SessionLocal, create_tables, Organization, Invite, User
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
import uuid
import logging
import os
from datetime import datetime
from passlib.hash import bcrypt
from dotenv import load_dotenv
from templates import (
    home_template, join_team_template, signup_form_template,
    success_template, error_template, org_registered_template
)
from login_template import login_template

# Load environment variables
load_dotenv()

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Invite Demo", description="Organization invite system")

# Configuration
BASE_URL = os.getenv("BASE_URL", "http://localhost:8000")

try:
    create_tables()  # ensure DB tables exist when app starts
    logger.info("Database tables created successfully")
except Exception as e:
    logger.error(f"Failed to create database tables: {e}")
    raise

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Home ---
@app.get("/", response_class=HTMLResponse)
def home():
    return home_template()

# --- Join Team Page ---
@app.get("/join", response_class=HTMLResponse)
def join_team():
    return join_team_template()

# --- Join with Organization ID ---
@app.post("/join_with_orgid", response_class=HTMLResponse)
def join_with_orgid(org_id: str = Form(...), db: Session = Depends(get_db)):
    try:
        # Validate organization exists
        org = db.query(Organization).filter(Organization.org_id == org_id).first()
        if not org:
            return HTMLResponse(error_template(
                "Invalid Organization ID",
                "The organization ID you entered does not exist. Please check and try again."
            ))
        
        # Redirect to signup GET endpoint with org_id
        return RedirectResponse(url=f"/signup?org_id={org_id}", status_code=303)
    except Exception as e:
        logger.error(f"Error processing org ID {org_id}: {e}")
        return HTMLResponse(error_template(
            "Processing Error",
            "An error occurred while processing your request. Please try again."
        ))

# --- Login Routes ---
@app.get("/login", response_class=HTMLResponse)
def login_form():
    return login_template()

@app.post("/login", response_class=HTMLResponse)
def login(org_id: str = Form(...), email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    try:
        # Validate organization exists
        org = db.query(Organization).filter(Organization.org_id == org_id).first()
        if not org:
            return HTMLResponse(error_template(
                "Invalid Organization",
                "The organization ID does not exist."
            ))
        
        # Find user
        user = db.query(User).filter(User.email == email, User.org_id == org_id).first()
        if not user:
            return HTMLResponse(error_template(
                "Invalid Credentials",
                "Email or password is incorrect."
            ))
        
        # Verify password
        if not bcrypt.verify(password, user.password_hash):
            return HTMLResponse(error_template(
                "Invalid Credentials",
                "Email or password is incorrect."
            ))
        
        logger.info(f"User {email} logged in successfully for org: {org_id}")
        
        return HTMLResponse(success_template(
            "Login Successful!",
            f"Welcome back, <strong>{user.full_name}</strong>! You are now signed in to <strong>{org.name}</strong>."
        ))
    except SQLAlchemyError as e:
        logger.error(f"Database error during login: {e}")
        return HTMLResponse(error_template(
            "Database Error",
            "A database error occurred. Please try again."
        ))
    except Exception as e:
        logger.error(f"Unexpected error during login: {e}")
        return HTMLResponse(error_template(
            "Unexpected Error",
            "An unexpected error occurred. Please try again."
        ))

@app.post("/register_org", response_class=HTMLResponse)
def register_org(name: str = Form(...), admin_name: str = Form(...), contact_email: str = Form(...), password: str = Form(...), db: Session = Depends(get_db)):
    try:
        # Check if organization already exists
        existing_org = db.query(Organization).filter(Organization.contact_email == contact_email).first()
        if existing_org:
            return HTMLResponse(error_template(
                "Organization Already Exists",
                "An organization with this email address is already registered."
            ))
        
        # Validate password length
        if len(password) < 6:
            return HTMLResponse(error_template(
                "Invalid Password",
                "Password must be at least 6 characters long."
            ))
        
        org_id = str(uuid.uuid4())[:8]
        org = Organization(name=name, contact_email=contact_email, org_id=org_id)
        db.add(org)
        db.commit()
        db.refresh(org)
        
        # Create admin user
        admin_user = User(email=contact_email, password_hash=bcrypt.hash(password), org_id=org_id, full_name=admin_name)
        db.add(admin_user)
        db.commit()
        
        invite_code = str(uuid.uuid4())
        invite = Invite(org_id=org_id, invite_code=invite_code)
        db.add(invite)
        db.commit()
        
        invite_link = f"{BASE_URL}/invite/{invite_code}"
        logger.info(f"Organization '{name}' registered with ID: {org_id}")
        
        return HTMLResponse(org_registered_template(org_id, name, invite_link))
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Database error during organization registration: {e}")
        return HTMLResponse(error_template(
            "Database Error",
            "A database error occurred. Please try again."
        ))
    except Exception as e:
        db.rollback()
        logger.error(f"Unexpected error during organization registration: {e}")
        return HTMLResponse(error_template(
            "Unexpected Error",
            "An unexpected error occurred. Please try again."
        ))

# --- Invite link handler ---
@app.get("/invite/{invite_code}")
def use_invite(invite_code: str, request: Request, db: Session = Depends(get_db)):
    try:
        invite = db.query(Invite).filter(Invite.invite_code == invite_code).first()
        if not invite:
            logger.warning(f"Invalid invite code attempted: {invite_code}")
            return HTMLResponse(error_template(
                "Invalid Invite Link",
                "This invite link is not valid or may have been removed."
            ))
        
        # Check if invite has expired
        if invite.expires_at < datetime.utcnow():
            logger.warning(f"Expired invite code attempted: {invite_code}")
            return HTMLResponse(error_template(
                "Invite Link Expired",
                "This invite link has expired. Please contact the organization for a new invite."
            ))
        
        logger.info(f"Valid invite used: {invite_code} for org: {invite.org_id}")
        return RedirectResponse(url=f"/signup?org_id={invite.org_id}")
    except Exception as e:
        logger.error(f"Error processing invite {invite_code}: {e}")
        return HTMLResponse(error_template(
            "Processing Error",
            "An error occurred processing the invite. Please try again."
        ))

# --- Signup form ---
@app.get("/signup", response_class=HTMLResponse)
def signup_form(org_id: str = "", db: Session = Depends(get_db)):
    if org_id:
        # Get organization name for display
        org = db.query(Organization).filter(Organization.org_id == org_id).first()
        org_name = org.name if org else ""
        return signup_form_template(org_id, org_name)
    return signup_form_template()

@app.post("/signup")
def signup(email: str = Form(None), password: str = Form(None), org_id: str = Form(None), full_name: str = Form(None), db: Session = Depends(get_db)):
    try:
        # If org_id is missing, this is an invalid request
        if not org_id:
            return HTMLResponse(error_template(
                "Missing Organization ID",
                "Organization ID is required. Please use a valid invite link or enter your organization ID."
            ))
        
        # Validate organization exists
        org = db.query(Organization).filter(Organization.org_id == org_id).first()
        if not org:
            return HTMLResponse(error_template(
                "Invalid Organization",
                "The organization ID is not valid."
            ))
        
        # Check if required fields are provided (this means user is actually signing up)
        if not email or not password or not full_name:
            # If fields are missing, show error instead of redirect to avoid loop
            return HTMLResponse(error_template(
                "Missing Required Fields",
                "Please fill in all required fields: Full Name, Email, and Password."
            ))
        
        # Check if user already exists
        if db.query(User).filter(User.email == email).first():
            return HTMLResponse(error_template(
                "User Already Exists",
                "A user with this email already exists. Please use a different email or contact support."
            ))
        
        # Validate password length
        if len(password) < 6:
            return HTMLResponse(error_template(
                "Invalid Password",
                "Password must be at least 6 characters long."
            ))
        
        user = User(email=email, password_hash=bcrypt.hash(password), org_id=org_id, full_name=full_name)
        db.add(user)
        db.commit()
        
        logger.info(f"New user registered: {email} for org: {org_id}")
        
        return HTMLResponse(success_template(
            "Registration Successful!",
            f"Welcome! User <strong>{email}</strong> has been registered under organization <strong>{org.name}</strong>."
        ))
    except SQLAlchemyError as e:
        db.rollback()
        logger.error(f"Database error during user signup: {e}")
        return HTMLResponse(error_template(
            "Database Error",
            "A database error occurred. Please try again."
        ))
    except Exception as e:
        db.rollback()
        logger.error(f"Unexpected error during user signup: {e}")
        return HTMLResponse(error_template(
            "Unexpected Error",
            "An unexpected error occurred. Please try again."
        ))
