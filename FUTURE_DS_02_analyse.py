import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta

# Configuration de l'auteur
AUTHOR = "BAMBA AMARA CHRISTIAN"

# 1. GÉNÉRATION DES DONNÉES (Simulation SaaS)
np.random.seed(42)
n_customers = 2000

# Dates d'inscription sur les 2 dernières années
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 12, 31)

signup_dates = [start_date + timedelta(days=np.random.randint(0, (end_date - start_date).days)) for _ in range(n_customers)]

# Caractéristiques clients
plans = ['Basic', 'Pro', 'Enterprise']
regions = ['Abidjan', 'Bouaké', 'San-Pédro', 'Korhogo', 'Yamoussoukro']
segments = ['Startup', 'PME', 'Grande Entreprise']

data = {
    'customer_id': [f'CUST-{i:04d}' for i in range(1, n_customers + 1)],
    'signup_date': signup_dates,
    'plan': np.random.choice(plans, n_customers, p=[0.5, 0.35, 0.15]),
    'region': np.random.choice(regions, n_customers),
    'segment': np.random.choice(segments, n_customers),
    'monthly_revenue': [],
    'last_login_days_ago': np.random.randint(0, 60, n_customers),
    'support_tickets': np.random.randint(0, 10, n_customers),
    'is_churned': []
}

# Logique pour le revenu et le churn
for i in range(n_customers):
    plan = data['plan'][i]
    rev = 15000 if plan == 'Basic' else (45000 if plan == 'Pro' else 120000)
    data['monthly_revenue'].append(rev)
    
    # Probabilité de churn basée sur le plan et l'activité
    churn_prob = 0.1
    if plan == 'Basic': churn_prob += 0.15
    if data['last_login_days_ago'][i] > 30: churn_prob += 0.4
    if data['support_tickets'][i] > 5: churn_prob += 0.2
    
    data['is_churned'].append(1 if np.random.random() < churn_prob else 0)

df = pd.DataFrame(data)

# Calcul de la durée de vie (tenure) pour les churned
df['tenure_months'] = df.apply(lambda x: np.random.randint(1, 24) if x['is_churned'] == 1 else (end_date - x['signup_date']).days // 30, axis=1)

# 2. ANALYSE
churn_rate = df['is_churned'].mean()
total_rev = df[df['is_churned'] == 0]['monthly_revenue'].sum()

# Export des données
df.to_csv('/home/ubuntu/churn_analysis/data/FUTURE_DS_02_donnees_clients.csv', index=False)

# 3. VISUALISATIONS
plt.style.use('ggplot')
fig, axes = plt.subplots(2, 2, figsize=(16, 12))
fig.suptitle(f'Analyse du Churn & Rétention - Développé par {AUTHOR}', fontsize=20)

# Plot 1: Taux de Churn par Plan
sns.barplot(x='plan', y='is_churned', data=df, ax=axes[0, 0], palette='viridis')
axes[0, 0].set_title('Taux de Churn par Plan d\'Abonnement')
axes[0, 0].set_ylabel('Taux de Churn')

# Plot 2: Distribution de la Tenure
sns.histplot(df[df['is_churned'] == 1]['tenure_months'], kde=True, ax=axes[0, 1], color='red', label='Churned')
sns.histplot(df[df['is_churned'] == 0]['tenure_months'], kde=True, ax=axes[0, 1], color='green', label='Actifs')
axes[0, 1].set_title('Distribution de la Durée de Vie (Mois)')
axes[0, 1].legend()

# Plot 3: Churn vs Support Tickets
sns.boxplot(x='is_churned', y='support_tickets', data=df, ax=axes[1, 0])
axes[1, 0].set_title('Tickets Support vs Churn')
axes[1, 0].set_xticklabels(['Actifs', 'Churned'])

# Plot 4: Revenu par Région (Clients Actifs)
active_df = df[df['is_churned'] == 0]
active_df.groupby('region')['monthly_revenue'].sum().plot(kind='pie', autopct='%1.1f%%', ax=axes[1, 1])
axes[1, 1].set_title('Répartition du Revenu Mensuel par Région')

plt.tight_layout(rect=[0, 0.03, 1, 0.95])
plt.savefig('/home/ubuntu/churn_analysis/FUTURE_DS_02_dashboard_retention.png')

print(f"Analyse terminée. Taux de churn global: {churn_rate:.2%}")
print(f"Dashboard sauvegardé sous: /home/ubuntu/churn_analysis/FUTURE_DS_02_dashboard_retention.png")
