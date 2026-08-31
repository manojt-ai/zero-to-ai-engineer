earnings = [1000, 5000, 2000, 10000, 3000, 8000]

qualified_projects = 0
qualified_earnings = 0 
 
for earning in earnings:
    if earning >=5000:
        qualified_projects += 1
        qualified_earnings += earning
        
print(f"Qualified Projects: {qualified_projects}")
print(f"Qualified Earnings: {qualified_earnings}")  