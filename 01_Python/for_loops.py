services = [
    "Python Automation",
    "Data Analysis",
    "AI Chatbot",
    "AI Agent"
]

prices = [2000, 3000, 7000, 10000]

q_services = 0
q_earnings = 0

for i, (service,price) in enumerate(zip(services,prices),start = 1):
    print(f"{i}. {service} : {price}")
    if price >= 5000:
        q_services += 1
        q_earnings += price
        
print(f"Qualified Services : {q_services} \nQualified Earnings : {q_earnings}")
        