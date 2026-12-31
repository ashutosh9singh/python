berth_types = ["UB","MB","LB", "SU","SL", None]

def analyze_bookings(bookings, task):
    if task=="ticket_prices":
        result={}
        for i in bookings:
            count=0
            for j in bookings[i]["passengers"]:
                count+=1
            result[i]=(bookings[i]["ticket_rate"])*count

        return result

    if task=="total_revenue":
        revenue=0
        for i in bookings:
            count=0
            ticket_pr=bookings[i]["ticket_rate"]
            for j in bookings[i]["passengers"]:
                count+=1
            revenue+=count*ticket_pr

        return revenue

    if task=="berth_preference_count":
        preference={"LB":0,"MB":0,"SL":0,"SU":0,"UB":0, None:0}
        for i in bookings:
            for j in bookings[i]["passengers"]:
                berth=j[1]
                preference[berth]+=1
        return preference

    if task=="coach_type_count":
        type_dict={}
        for i in bookings:
            coach_ty=bookings[i]["coach_type"]
            if coach_ty not in type_dict:
                type_dict[coach_ty]=0
            type_dict[coach_ty]+=len(bookings[i]["passengers"])
        return type_dict
