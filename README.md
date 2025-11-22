# AI4Reach

AI4Reach is an inclusive, low-resource AI assistant prototype designed to deliver simplified, actionable information to marginalized communities via SMS, IVR, and offline mobile apps.

## Quickstart (backend)

1. Create a Python 3.8+ virtualenv and activate it:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install requirements:
   ```bash
   pip install -r backend/requirements.txt
   ```
3. Run the Flask app:
   ```bash
   cd backend
   python app.py
   ```
4. Health check: `GET http://localhost:5000/health`

## SMS/IVR
- Configure Twilio via environment variables `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM` or set `SMS_PROVIDER` to a local gateway.

## Docker
Build and run using docker-compose:
```bash
docker-compose up --build
```

## Android
See `android_app/README.md` for details. The Android project is a minimal scaffold and intended to be opened in Android Studio.
