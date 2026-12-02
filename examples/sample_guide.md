# Deploy a Python Application

## 1. Prerequisites

- Python 3.9 or later
- Project source code
- Windows PowerShell or another terminal

## 2. Create a virtual environment

1. Open PowerShell in the project directory.
2. Create the environment:

   ```powershell
   py -m venv .venv
   ```

3. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

## 3. Install dependencies

Run:

```powershell
py -m pip install -r requirements.txt
```

## 4. Configure the application

| Setting | Value |
|---|---|
| Environment | Development |
| Host | 127.0.0.1 |
| Port | 8000 |

> **Important:** Store credentials in environment variables. Do not paste API keys into source code.

## 5. Test the application

1. Start the application using its documented start command.
2. Open the local application URL.
3. Confirm the expected page or health endpoint loads.

## 6. Troubleshooting

| Problem | What to check |
|---|---|
| Python not found | Check `py --version` or `python --version`. |
| Missing package | Install dependencies from `requirements.txt`. |
| Port already in use | Stop the other process or configure another port. |

## 7. Final checklist

- [ ] Virtual environment created
- [ ] Dependencies installed
- [ ] Application starts
- [ ] Application responds as expected
