## Digital Forensics Platform

### Email Delivery Setup

The backend can automatically email generated output files after analysis completes.
The same email configuration is also used for owner notifications when a user registers or logs in successfully.

You can configure the sender in either of these ways:

1. Set environment variables before starting the server:

```powershell
$env:EMAIL_USER="your-gmail-address@gmail.com"
$env:EMAIL_PASS="your-gmail-app-password"
```

2. Or create a project `.env` file in the repo root with:

```env
EMAIL_USER=your-gmail-address@gmail.com
EMAIL_PASS=your-gmail-app-password
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_SSL=false
```

Optional SMTP settings:

```powershell
$env:EMAIL_HOST="smtp.gmail.com"
$env:EMAIL_PORT="587"
$env:EMAIL_USE_SSL="false"
```

Optional owner alert settings:

```powershell
$env:DFP_NOTIFY_OWNER_ON_REGISTER="true"
$env:DFP_NOTIFY_OWNER_ON_LOGIN="true"
$env:DFP_NOTIFY_OWNER_ON_OWNER_LOGIN="false"
```

Notes:

- Use a Gmail App Password, not your normal Gmail password.
- When `EMAIL_USER` and `EMAIL_PASS` are missing, analysis still runs, but email delivery is skipped safely.
- Owner auth alerts never include plaintext passwords.

### What Gets Emailed

After processing completes, the backend prepares an in-memory archive and emails:

- analysis result JSON
- summary text
- internal and external tool output
- content scan data
- account snapshot data
- related evidence/database metadata

The email subject is:

```text
Project Output Files
```

### Frontend Workflow

1. Open the dashboard.
2. Enter the destination address in the `Output Email` field.
3. Run analysis.
4. The backend will automatically send the generated outputs to that inbox.
5. Use `Send To Email` to resend the latest account outputs manually.

### Run

```powershell
.\start_project.bat
```

### Docker / Railway Deploy

This repo now includes a root `Dockerfile` that Railway can detect automatically.

Railway setup:

1. Deploy this repository as a single service.
2. Railway will build with the root `Dockerfile`.
3. Generate a public domain for the service.
4. Add your mail variables in Railway if you want email delivery:
   `EMAIL_USER`, `EMAIL_PASS`, `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_USE_SSL`
5. Attach a Railway Volume if you want SQLite and account snapshot data to survive redeploys.

Persistent storage:

- The app now uses `DFP_DATA_DIR` when set.
- If a Railway Volume is attached, the app also auto-detects `RAILWAY_VOLUME_MOUNT_PATH`.
- Recommended Railway volume mount path: `/app/data`
- With a volume attached, the app stores `forensics.db`, `tool_paths.json`, and `account_data/` in that mounted path.

Railway runtime notes:

- The container listens on `0.0.0.0:$PORT`, which matches Railway's networking requirements.
- The static frontend is served by the FastAPI backend, so you only need one Railway service.
- Native Windows desktop forensic tools such as Autopsy GUI, FTK Imager, Wireshark GUI, and OSForensics will not run inside Railway's Linux container unless you replace them with Linux-compatible tool binaries and configure their paths.
