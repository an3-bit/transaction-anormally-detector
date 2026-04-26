import pandas as pd
from pathlib import Path

def detect_anomalies():
    data_dir = Path(__file__).parent / 'data'
    input_path = data_dir / 'transactions.csv'
    output_path = data_dir / 'flagged_alerts.csv'
    
    df = pd.read_csv(input_path)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    
    # Sort for rolling window operations
    df = df.sort_values(by=['account_id', 'timestamp']).reset_index(drop=True)
    
    reasons_series = pd.Series([[] for _ in range(len(df))], index=df.index)
    
    # Rule 1: High amount
    # Transactions over KES 30,000 are unusual for normal daily usage and could indicate large-scale funds extraction or money laundering.
    high_amount_mask = df['amount'] > 30000
    for idx in df[high_amount_mask].index:
        reasons_series[idx].append('High amount')
        
    # Rule 2: Odd hours
    # Transactions between midnight and 5am are high-risk in banking; most fraud occurs outside business hours when users are asleep and less likely to notice alerts.
    odd_hours_mask = df['timestamp'].dt.hour.between(0, 4)
    for idx in df[odd_hours_mask].index:
        reasons_series[idx].append('Odd hours')
        
    # Rule 3: Foreign transaction
    # Unexpected transactions from outside the account holder's primary country (Kenya) often indicate card cloning or compromised online banking credentials from abroad.
    foreign_mask = df['location'] != 'Kenya'
    for idx in df[foreign_mask].index:
        reasons_series[idx].append('Foreign transaction')
        
    # Rule 4: Suspicious IP
    # External transactions originating from private/internal IP ranges (192.168.x.x or 10.x.x.x) suggest potential SSRF (Server-Side Request Forgery) attacks or misconfigured internal gateways being exploited by attackers.
    suspicious_ip_mask = df['ip_address'].astype(str).str.startswith('192.168.') | df['ip_address'].astype(str).str.startswith('10.')
    for idx in df[suspicious_ip_mask].index:
        reasons_series[idx].append('Suspicious IP')
        
    # Rule 5: Rapid repeat
    # Multiple rapid transactions from the same account within a short window (10 mins) indicate a "smash and grab" carding attack or automated script draining an account.
    df_indexed = df.set_index('timestamp')
    for account_id, group in df_indexed.groupby('account_id'):
        rolling_count = group.rolling('10min').transaction_id.count()
        # Find periods where count > 3
        rapid_periods = rolling_count[rolling_count > 3]
        if not rapid_periods.empty:
            for ts in rapid_periods.index:
                window_start = ts - pd.Timedelta(minutes=10)
                # Find the original indices of these transactions
                mask = (df['account_id'] == account_id) & (df['timestamp'] > window_start) & (df['timestamp'] <= ts)
                for idx in df[mask].index:
                    if 'Rapid repeat' not in reasons_series[idx]:
                        reasons_series[idx].append('Rapid repeat')

    df['flag_reason'] = ["; ".join(reasons) for reasons in reasons_series]
    
    # Filter flagged transactions
    flagged_df = df[df['flag_reason'] != ""]
    
    # Ensure data directory exists
    data_dir.mkdir(exist_ok=True)
    flagged_df.to_csv(output_path, index=False)
    
    # Print summary
    print(f"Total transactions scanned: {len(df)}")
    print(f"Total flagged: {len(flagged_df)}")
    
    reason_counts = {}
    for reasons_str in flagged_df['flag_reason']:
        for reason in reasons_str.split('; '):
            if reason:
                reason_counts[reason] = reason_counts.get(reason, 0) + 1
                
    print("\nBreakdown by flag reason:")
    for reason, count in sorted(reason_counts.items(), key=lambda item: item[1], reverse=True):
        print(f"  - {reason}: {count}")

    return flagged_df

if __name__ == "__main__":
    detect_anomalies()
