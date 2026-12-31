def process_employees(employee_list: list, request: str):
    if request=="total_tasks_completed":
        task_comp=0
        for emp in employee_list:
            task_comp+=emp["tasks_completed"]
        return task_comp

    if request=="most_efficient_employee":
        efficiency=-1.0
        employee_id=0
        hours_worked=0

        for emp in employee_list:
            current_eff=emp["tasks_completed"]/emp["hours_worked"]

            if efficiency<current_eff:
                efficiency=current_eff
                employee_id=emp["employee_id"]
                hours_worked = emp["hours_worked"]

            elif efficiency==current_eff and emp["hours_worked"]<hours_worked:
                employee_id=emp["employee_id"]
                hours_worked=emp["hours_worked"]

        return employee_id

    if request=="sort_by_hours_worked":
        temp=[]
        for emp in employee_list:
            temp.append((emp["hours_worked"], emp["tasks_completed"], emp["employee_id"]))
        temp.sort(reverse=True)
        result =[]
        for items in temp:
            result.append(items[2])
        return result

    if request=="productive_team_members":
        result=[]
        for emp in employee_list:
            if emp["tasks_completed"]>=20:
                result.append(emp["employee_id"])
        return result
