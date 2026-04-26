import pandas as pd
import random
from faker import Faker
import uuid
from datetime import datetime, timedelta
from pathlib import Path

def generate_transactions():
    fake = Faker()
    num_records = 10000
    
    # 80% Kenya, 20% random
    locations = ['Kenya'] * 80 + [fake.country() for _ in range(20)]
    transaction_types = ['purchase', 'withdrawal', 'transfer', 'online_payment']
    
    data = []
    
    # Pre-generate some account IDs to simulate repeat transactions
    accounts = [str(random.randint(10000000, 99999999)) for _ in range(2000)]
    
    for _ in range(num_records):
        transaction_id = str(uuid.uuid4())
        account_id = random.choice(accounts)
        
        # Amount: mostly small, occasionally large
        is_large = random.choices([True, False], weights=[0.05, 0.95])[0]
        if is_large:
            amount = round(random.uniform(20000.0, 50000.0), 2)
        else:
            amount = round(random.uniform(1.0, 5000.0), 2)
            
        # Timestamp within last 90 days
        days_ago = random.randint(0, 90)
        seconds_ago = random.randint(0, 86400)
        timestamp = datetime.now() - timedelta(days=days_ago, seconds=seconds_ago)
        
        location = random.choice(locations)
        transaction_type = random.choice(transaction_types)
        
        # IP Address: normally public, occasionally private
        is_private_ip = random.choices([True, False], weights=[0.05, 0.95])[0]
        if is_private_ip:
            ip_address = fake.ipv4_private()
        else:
            ip_address = fake.ipv4_public()
            
        status = 'completed'
        
        data.append({
            'transaction_id': transaction_id,
            'account_id': account_id,
            'amount': amount,
            'timestamp': timestamp,
            'location': location,
            'transaction_type': transaction_type,
            'ip_address': ip_address,
            'status': status
        })
        
    df = pd.DataFrame(data)
    
    # Ensure data directory exists
    output_dir = Path(__file__).parent / 'data'
    output_dir.mkdir(exist_ok=True)
    
    output_path = output_dir / 'transactions.csv'
    df.to_csv(output_path, index=False)
    
if __name__ == "__main__":
    generate_transactions()
