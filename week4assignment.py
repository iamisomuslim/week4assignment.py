#Variant3
#Hotel stay pricer
def hotel_stay(nights,room_type,num_guests=1,is_member=False):
    total = 0
    if room_type == "standard":
        total = nights*350000
    elif room_type == "deluxe":
        total = nights*550000
    elif room_type == "suite":
        total = nights*900000
    if num_guests>2:
        extra_guests=num_guests-2
        total+=extra_guests*80000*nights
    if nights>=7:
        total*=0.9
    elif 3<=nights<=6:
        total*=0.95
    if is_member:
        total*=0.88
    return round(total)
        
print(hotel_stay(2, "standard"))
    
print(hotel_stay(7, "deluxe", num_guests=3))

print(hotel_stay(3, "suite", is_member=True))

print(hotel_stay(5, "standard", num_guests=4, is_member=True))