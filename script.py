funcionario = [

    {"worker": "26", "work_hour": 100, "hour_value": 5.55},

    {"worker": "1", "work_hour": 200, "hour_value": 20.50},

    {"worker": "6", "work_hour": 145, "hour_value": 15.55}

]

for i in funcionario:
    worker = i["worker"]
    work_hour = i["work_hour"]
    hour_value = float (i["hour_value"])


    def month_salary(worker, work_hour, hour_value):
        total = float (hour_value * work_hour)
        return total


    print("NUMBER =", worker)
    flamengo = month_salary(worker, work_hour, hour_value)
    print(f"SALARY = U$ {flamengo:.2f}")