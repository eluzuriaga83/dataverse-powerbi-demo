import random, csv
from datetime import date, timedelta

random.seed(42)
industries = ['Healthcare','Real Estate','Legal','Retail','Nonprofit']
tiers = {"Basic":20, "Standard":40, "Premium":80}
clients = [f"Client {c}" for c in "ABCDEFGHIJKLMNO"]
agents = [("Ana", "Billing"), ("Luis", "Billing"), ("Maya", "Scheduling"), ("Omar", "Scheduling"),
          ("Priya", "IT Support"), ("Sam", "IT Support"), ("Grace", "HR"), ("Leo", "HR")]
team_type = {"Billing": "Billing", "Scheduling": "Scheduling", "IT Support": "IT", "HR": "HR"}

with open("./files/clients.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["Client Name", "Industry", "Plan Tier", "Start Date", "Monthly Hours Purchased"])
    for c in clients:
        tier = random.choice(list(tiers))
        w.writerow([c, random.choice(industries), tier, date(2025, random.randint(1, 12), 1), tiers[tier]])

'''with open('./files/agents.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Agent Name', 'Team', 'Hire Date'])
    
    for name, team in agents:
        hire_date =  date(2024, random.randint(1, 12), 15)
        
        writer.writerow([name, team, hire_date])

with open('./files/service_requests.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Client', 'Agent', 'Request Type', 'Priority','Status', 'Opened On', 'Closed On', 'Hours Spent','Satisfaction'])
    
 
    for _ in range(300):  # Each client can have 1 to 5 requests
        name, team = random.choice(agents)
        opened = date(2026,1,1) + timedelta(days=random.randint(0, 333))
        status = random.choices(["Closed", "In Progress", "Open"], [70, 15, 15])[0]
        closed = opened + timedelta(days=random.choice([0, 1, 1, 2, 2, 3, 4, 6, 9])) if status == "Closed" else ""
        satisfaction = random.choice([3, 4, 4, 5, 5]) if status == "Closed" else ""
        writer.writerow([random.choice(clients)[0], name, team_type[team], random.choice(["Low", "Medium", "High"]), 
                         status, opened, closed, round(random.uniform(0.5, 6), 1), satisfaction])
        '''