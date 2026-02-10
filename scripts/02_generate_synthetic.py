import pandas as pd
import numpy as np
from faker import Faker
import uuid
import os

os.makedirs('data', exist_ok=True)

fake = Faker()
np.random.seed(42)

# ============ CUSTOMERS ============
print("Generating customers...")
n_customers = 5000

customers = pd.DataFrame({
    'customer_id': [f"CUST-{uuid.uuid4().hex[:8].upper()}" for _ in range(n_customers)],
    'name': [fake.name() for _ in range(n_customers)],
    'email': [fake.email() for _ in range(n_customers)],
    'company': [fake.company() for _ in range(n_customers)],
    'industry': np.random.choice(
        ['Technology', 'Healthcare', 'Finance', 'Retail', 'Manufacturing',
         'Education', 'Media', 'Logistics', 'Energy', 'Consulting'],
        n_customers
    ),
    'tier': np.random.choice(
        ['free', 'starter', 'professional', 'enterprise'],
        n_customers,
        p=[0.4, 0.3, 0.2, 0.1]
    ),
    'country': [fake.country() for _ in range(n_customers)],
    'created_at': [fake.date_time_between(start_date='-3y', end_date='now').isoformat() for _ in range(n_customers)]
})
customers.to_csv('data/customers.csv', index=False)
print(f"✓ Saved data/customers.csv ({n_customers} rows)")

# ============ AGENTS ============
print("Generating agents...")
n_agents = 50

agents = pd.DataFrame({
    'agent_id': [f"AGT-{uuid.uuid4().hex[:6].upper()}" for _ in range(n_agents)],
    'name': [fake.name() for _ in range(n_agents)],
    'email': [fake.company_email() for _ in range(n_agents)],
    'department': np.random.choice(
        ['Technical Support', 'Billing and Payments', 'Customer Service',
         'Product Support', 'IT Support', 'Sales and Pre-Sales'],
        n_agents
    ),
    'skills': [str(list(np.random.choice(
        ['Network', 'Security', 'Billing', 'Product', 'Hardware',
         'Software', 'Cloud', 'Database', 'API', 'Mobile'],
        np.random.randint(2, 5), replace=False
    ))) for _ in range(n_agents)],
    'hire_date': [fake.date_between(start_date='-5y', end_date='-30d').isoformat() for _ in range(n_agents)],
    'capacity': np.random.randint(5, 15, n_agents)
})
agents.to_csv('data/agents.csv', index=False)
print(f"✓ Saved data/agents.csv ({n_agents} rows)")

# ============ PRODUCTS ============
print("Generating products...")
products = pd.DataFrame({
    'product_id': ['PROD-001', 'PROD-002', 'PROD-003', 'PROD-004',
                   'PROD-005', 'PROD-006', 'PROD-007', 'PROD-008'],
    'name': ['CloudSync Pro', 'DataVault', 'SecureConnect', 'AnalyticsHub',
             'DevOps Pipeline', 'API Gateway', 'Mobile SDK', 'Enterprise SSO'],
    'category': ['Storage', 'Database', 'Security', 'Analytics',
                 'DevOps', 'Integration', 'Mobile', 'Security'],
    'version': ['3.2.1', '2.8.0', '4.1.0', '2.0.5', '1.9.3', '3.0.0', '2.5.0', '1.2.0'],
    'release_date': ['2024-01-15', '2024-03-20', '2024-02-10', '2024-04-01',
                     '2024-05-15', '2024-06-01', '2024-07-10', '2024-08-01'],
    'status': ['active', 'active', 'active', 'active', 'active', 'beta', 'active', 'active']
})
products.to_csv('data/products.csv', index=False)
print(f"✓ Saved data/products.csv ({len(products)} rows)")

# ============ SLA POLICIES ============
print("Generating SLA policies...")
sla_policies = pd.DataFrame({
    'policy_id': [f'SLA-{str(i).zfill(3)}' for i in range(1, 13)],
    'priority': ['high', 'high', 'high', 'medium', 'medium', 'medium',
                 'low', 'low', 'low', 'high', 'medium', 'low'],
    'customer_tier': ['enterprise', 'professional', 'starter', 'enterprise',
                      'professional', 'starter', 'enterprise', 'professional',
                      'starter', 'free', 'free', 'free'],
    'first_response_hours': [1, 2, 4, 2, 4, 8, 4, 8, 24, 8, 24, 48],
    'resolution_hours': [4, 8, 24, 8, 24, 48, 24, 48, 72, 48, 72, 120]
})
sla_policies.to_csv('data/sla_policies.csv', index=False)
print(f"✓ Saved data/sla_policies.csv ({len(sla_policies)} rows)")

print("\n✅ All synthetic data generated!")