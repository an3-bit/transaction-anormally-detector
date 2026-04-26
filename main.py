import generate_data
import detector
import alert
from datetime import datetime

def log_step(step_num, total_steps, message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{timestamp}] Step {step_num}/{total_steps}: {message}")

def main():
    total_steps = 3
    
    log_step(1, total_steps, "Generating transaction data...")
    generate_data.generate_transactions()
    
    log_step(2, total_steps, "Scanning and flagging anomalies...")
    flagged_df = detector.detect_anomalies()
    
    log_step(3, total_steps, "Sending email summary...")
    alert.send_alert(flagged_df)
    
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    print(f"[{timestamp}] Pipeline completed successfully.")

if __name__ == "__main__":
    main()
