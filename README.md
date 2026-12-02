# Library Management System

A simple Library Management System built with **Python** and a **MySQL-compatible database**. It can connect to a local MySQL server or TiDB Cloud.

## Features

- Add and view students
- Add and view books
- Issue books
- Return books

## Use with TiDB Cloud (recommended)

### 1. Create the database and tables

In your TiDB Cloud SQL Editor, run the contents of [schema.sql](schema.sql). The script creates the `library` database and its tables.

### 2. Get your TiDB connection details

In the TiDB Cloud console, open your cluster's **Connect** page and choose **Public Endpoint**.

You will need:
- Host
- Port (usually `4000`)
- Username
- A newly generated database password
- The downloaded CA certificate file

If a password has ever been pasted into a chat, committed to Git, or otherwise shared, rotate it in TiDB Cloud before using it.

### 3. Install the Python dependency

On Windows, open PowerShell in this project folder:

```powershell
py -m pip install -r requirements.txt
```

### 4. Set connection environment variables

Replace the example values with the details from your TiDB Cloud Connect page. Do not put your password in this repository.

```powershell
$env:DB_HOST = "your-cluster-host"
$env:DB_PORT = "4000"
$env:DB_USER = "your-tiDB-username"
$env:DB_PASSWORD = "your-new-password"
$env:DB_NAME = "library"
$env:DB_SSL_CA = "C:\path\to\isrgrootx1.pem"
```

Keep the CA path pointing to the certificate you downloaded. These PowerShell variables apply to the current terminal session.

### 5. Run the application

```powershell
py main.py
```

The application verifies the server certificate and hostname when connecting to TiDB Cloud.

## Local MySQL (alternative)

If you use a local MySQL server instead, set the same environment variables with your local host, port, username, password, database name, and an appropriate SSL configuration. For a local server that does not use TLS, update the connection settings in `main.py` accordingly.

## Security

- Never commit database passwords, connection URIs, or private keys.
- Keep credentials in environment variables or a local, untracked `.env` file (if you later add dotenv support).
- The CA certificate is used to verify the database server's TLS identity.
