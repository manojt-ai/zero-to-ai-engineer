def earning_calculation(project_completed,price_per_project = 2000):

    total_earnings = project_completed * price_per_project
    
    return total_earnings, project_completed

earnings_01, projects_01 = earning_calculation(3)
earnings_02, projects_02 = earning_calculation(5, 3000)
earnings_03, projects_03 = earning_calculation(10, 5000)

print("Projects_01 :",projects_01,"\nEarning_01 :",earnings_01)
print("Projects_02 :",projects_02,"\nEarning_02 :",earnings_02)
print("Projects_03 :",projects_03,"\nEarning_03 :",earnings_03)
