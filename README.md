# NHS AI-Powered Cybersecurity Training Management System
## Dissertation Project — Jean Pierre Baraka Muganza (Student ID: 2304461)
### Supervisor: James Williams | Newman University Birmingham

---

## 🆕 New Features in This Version

### 1. 3-Factor Authentication (3FA)
Login is enforced across three sequential steps:

| Step | Factor | Description |
|------|--------|-------------|
| 1 | **Password** | Username + password with approval check |
| 2 | **Email OTP** | 6-digit one-time code, expires in 10 minutes |
| 3a | **TOTP** | Google Authenticator / Authy (if set up) |
| 3b | **Device Fingerprint** | Browser/IP hash — trust or flag new devices |

> **Demo mode**: The OTP code is flashed on screen instead of being emailed.

### 2. New Employee Self-Registration
- Employees can register at `/auth/register`
- Account created as **pending** (cannot log in until approved)
- Admin receives an **instant notification** about new registrations
- Admin approves or rejects from `/admin/pending-approvals`
- Employee receives a notification on approval or rejection

### 3. Notification System
- Bell icon in the navbar with unread badge counter
- Dropdown preview of the 6 most recent notifications
- Full notifications page at `/auth/notifications`
- Mark individual or all notifications as read
- Triggered automatically by: logins, registrations, approvals, rejections

### 4. TOTP Authenticator Setup
- Link Google Authenticator / Authy from `/auth/setup-totp`
- QR code generated for easy scanning
- Manual secret key also shown for manual entry
- Once enabled, TOTP becomes the third factor (replaces device check)

---

## 🚀 Quick Start

```bash
# 1. Install Python dependencies
pip install flask flask-sqlalchemy flask-login flask-wtf werkzeug pyotp qrcode pillow

# 2. Run the application
python run.py

# 3. Open in browser
http://localhost:5000
```

## 🔐 Demo Credentials
All accounts use the password: `Password1!`

| Username | Role | Access |
|----------|------|--------|
| `admin` | Administrator | Full admin dashboard |
| `nurse_jones` | Nurse (Band 6) | Staff dashboard |
| `dr_smith` | Doctor (Band 8b) | Staff dashboard |
| `it_brown` | IT Technician (Band 7) | Staff dashboard |
| `pharm_davis` | Pharmacist (Band 6) | Staff dashboard |

## 📁 Project Structure

```
nhs_enhanced/
├── run.py                          # Application entry point
├── requirements.txt                # Python dependencies
├── nhs_app/
│   ├── app.py                      # Flask app factory + database seeding
│   ├── models.py                   # SQLAlchemy models (User, Module, etc.)
│   ├── user_loader.py              # Flask-Login user loader
│   ├── blueprints/
│   │   ├── auth.py                 # ✨ 3FA login, register, notifications, TOTP
│   │   ├── admin.py                # Admin dashboard, staff mgmt, approvals
│   │   ├── staff.py                # Staff dashboard, training, profile
│   │   ├── training.py             # Training modules
│   │   └── phishing.py             # Phishing simulations
│   └── templates/
│       ├── base.html               # ✨ Navbar with notification bell + 3FA badge
│       ├── auth/
│       │   ├── login.html          # ✨ Step 1 — password
│       │   ├── verify_otp.html     # ✨ Step 2 — email OTP
│       │   ├── verify_totp.html    # ✨ Step 3a — TOTP code
│       │   ├── verify_device.html  # ✨ Step 3b — device fingerprint
│       │   ├── register.html       # ✨ New employee self-registration
│       │   ├── setup_totp.html     # ✨ Authenticator app QR setup
│       │   └── notifications.html  # ✨ Full notifications page
│       ├── admin/
│       │   ├── pending_approvals.html  # ✨ Review new registrations
│       │   ├── manage_staff.html       # ✨ Shows approval status column
│       │   └── ...
│       └── staff/ training/ phishing/
```

## 🗄️ Database Models (New Fields)

### User (enhanced)
- `approved` — Boolean, False until admin approves
- `approval_status` — "pending" / "approved" / "rejected"
- `totp_secret` — Base32 secret for TOTP
- `totp_enabled` — Boolean
- `email_otp_code` — Current OTP code
- `email_otp_expires` — OTP expiry datetime
- `trusted_device_token` — SHA-256 device fingerprint

### Notification (new model)
- `user_id` — FK to User
- `title` — Short title
- `message` — Full message
- `type` — info / warning / success / danger
- `read` — Boolean
- `link` — Optional action URL

## 🔒 Security Notes (Dissertation)
- OTP codes are cryptographically random (Python `secrets` module)
- Device fingerprints use SHA-256 of User-Agent + Accept-Language + IP
- TOTP uses RFC 6238 compliant 30-second windows (via `pyotp`)
- All 3FA steps are enforced server-side via Flask session
- Accounts require explicit admin approval before first login
- All authentication events are written to the AuditLog table
