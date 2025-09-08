# Invite Demo System

A FastAPI-based organization invite system that allows organizations to register and generate invite links for user registration.

## Features

- 🏢 **Organization Registration**: Register organizations with contact information
- 🔗 **Invite Link Generation**: Automatic generation of secure invite links
- ⏰ **Invite Expiration**: Links expire after 7 days for security
- 👤 **User Registration**: Users can sign up using valid invite links
- 🎨 **Modern UI**: Clean, responsive web interface
- 📊 **Database Relations**: Proper foreign key relationships between models
- 🛡️ **Error Handling**: Comprehensive error handling and logging
- 🔐 **Password Security**: Bcrypt password hashing

## Installation

1. **Clone or download the project**
2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment** (optional):
   - Copy `.env` file and modify settings if needed
   - Default settings work for local development

## Usage

1. **Start the application**:
   ```bash
   uvicorn main:app --reload
   ```

2. **Open your browser** and go to: `http://localhost:8000`

3. **Register an organization**:
   - Click "Register New Organization"
   - Fill in organization name and contact email
   - Get your invite link

4. **Share the invite link** with people you want to invite

5. **Users can sign up** using the invite link

## API Endpoints

- `GET /` - Home page
- `GET /register_org` - Organization registration form
- `POST /register_org` - Submit organization registration
- `GET /invite/{invite_code}` - Process invite link
- `GET /signup` - User signup form
- `POST /signup` - Submit user registration

## Database Schema

### Organizations
- `id` - Primary key
- `name` - Organization name
- `contact_email` - Contact email
- `org_id` - Unique organization identifier
- `created_at` - Creation timestamp

### Invites
- `id` - Primary key
- `org_id` - Foreign key to organizations
- `invite_code` - Unique invite code (UUID)
- `created_at` - Creation timestamp
- `expires_at` - Expiration timestamp (7 days from creation)

### Users
- `id` - Primary key
- `email` - User email (unique)
- `password_hash` - Bcrypt hashed password
- `org_id` - Foreign key to organizations
- `created_at` - Creation timestamp

## Security Features

- ✅ Password hashing with bcrypt
- ✅ Invite link expiration (7 days)
- ✅ Input validation and sanitization
- ✅ Database error handling
- ✅ Comprehensive logging

## Configuration

Environment variables in `.env`:
- `BASE_URL` - Base URL for invite links (default: http://localhost:8000)
- `DATABASE_URL` - Database connection string (default: SQLite)
- `SECRET_KEY` - Application secret key
- `INVITE_EXPIRY_DAYS` - Invite expiration period (default: 7 days)

## Development

The application uses:
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Database ORM
- **SQLite** - Database (for demo purposes)
- **Passlib** - Password hashing
- **Uvicorn** - ASGI server

## File Structure

```
invite_demo/
├── main.py          # FastAPI application
├── models.py        # Database models
├── templates.py     # HTML templates
├── requirements.txt # Dependencies
├── .env            # Environment configuration
├── README.md       # This file
└── invite_demo.db  # SQLite database (created automatically)
```
