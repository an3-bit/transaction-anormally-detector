# Bank Transaction Anomaly Detector

A finance-sector cybersecurity automation tool that simulates a realistic bank transaction monitoring pipeline. This project generates synthetic banking data, scans it for fraudulent patterns, and automates alerting workflows for security operation centers (SOC).

## What This Project Does

In a modern banking environment, millions of transactions occur daily. It is impossible for human analysts to review every transfer manually. This tool acts as an automated "first line of defense". 

1. **Data Generation**: It creates 10,000 realistic bank transactions, mimicking normal user behavior mixed with hidden fraudulent activities.
2. **Detection Engine**: It processes these transactions using a robust rules engine based on real-world financial fraud indicators.
3. **Automated Alerting**: It isolates suspicious activities into an investigation file and immediately notifies the security team via an automated email briefing.

## How It Works: The Detection Rules

The detection engine uses five core rules. Each rule targets a specific, common vector of financial fraud:

1. **High Amount**
   - *Indicator*: Transaction amount exceeds KES 30,000.
   - *Why it matters*: Transactions over typical daily usage limits are unusual and often indicate large-scale funds extraction or money laundering attempts.

2. **Odd Hours**
   - *Indicator*: Transaction occurs between 00:00 and 04:59.
   - *Why it matters*: Transactions between midnight and 5am are high-risk. Most account takeovers and automated fraud occur outside business hours when users are asleep and less likely to notice push notifications or SMS alerts.

3. **Foreign Transaction**
   - *Indicator*: Transaction location is not the home country (Kenya).
   - *Why it matters*: Unexpected transactions from outside the account holder's primary country often indicate physical card cloning or compromised online banking credentials being exploited from abroad.

4. **Rapid Repeat**
   - *Indicator*: The same account makes more than 3 transactions within any 10-minute window.
   - *Why it matters*: Multiple rapid transactions indicate a "smash and grab" carding attack or an automated script rapidly draining an account before security controls can freeze it.

5. **Suspicious IP**
   - *Indicator*: External transactions originating from private/internal IP ranges (e.g., `192.168.x.x` or `10.x.x.x`).
   - *Why it matters*: Transactions on an external banking portal that report a private IP address strongly suggest a Server-Side Request Forgery (SSRF) attack, or that an internal gateway is misconfigured and being actively exploited.

## Setup Instructions

### 1. Create a Virtual Environment
```bash
python -m venv venv

# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Copy or update the `.env` file with your credentials:
```env
# Your Gmail address
EMAIL_USER=your_gmail_address@gmail.com

# Google App Password (not your normal Gmail password)
# Generate at: myaccount.google.com/apppasswords
EMAIL_PASS=your_google_app_password
```

### 4. Run the Pipeline
Execute the full monitoring cycle with a single command:
```bash
python main.py
```

## Sample Terminal Output

```text
[2025-04-26 08:32:11] Step 1/3: Generating transaction data...
[2025-04-26 08:32:15] Step 2/3: Scanning and flagging anomalies...
Total transactions scanned: 10000
Total flagged: 452

Breakdown by flag reason:
  - Odd hours: 215
  - Foreign transaction: 180
  - High amount: 48
  - Suspicious IP: 55
  - Rapid repeat: 12
[2025-04-26 08:32:16] Step 3/3: Sending email summary...
Alert email sent successfully.
[2025-04-26 08:32:17] Pipeline completed successfully.
```

## Technologies Used
- **Python 3.10+** - Core language
- **Pandas** - Vectorized data processing and analysis
- **Faker** - Synthetic data generation
- **smtplib** - Automated email dispatch
- **python-dotenv** - Secure credential management

*Note: This project demonstrates skills highly relevant to SOC analyst, fraud analyst, and security engineering roles within financial institutions.*
