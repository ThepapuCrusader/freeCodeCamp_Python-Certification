distance_mi = 4
is_raining = True
has_bike = True
has_car = False
has_ride_share_app = False

if distance_mi == 0 or distance_mi == 0.0:
    print(False)
elif distance_mi <= 1 and not is_raining:
    print(True)
elif distance_mi > 1 and distance_mi <= 6:
    if has_bike and not is_raining:
        print(True)
    else:
        print(False)
elif distance_mi > 6 and has_car or has_ride_share_app:
    print(True)
else:
    print(False)