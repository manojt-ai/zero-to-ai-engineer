def conditions(earned):
    if 0 <= earned <= 100:
        print("Start")
    elif 100 < earned <= 1000:
        print("First earning milestone")
    elif 1000 < earned <= 5000:
        print("First meaningful milestone")
    elif 5000 < earned <= 10000:
        print("Repeatable earning")
    elif 10000 < earned <= 300000:
        print("Early income system")
    elif earned == 300000:
        print("🏆 Mission achieved")
        
conditions(50)
conditions(150)
conditions(2000)
conditions(7000)
conditions(20000)
conditions(300000)