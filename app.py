def check_crowd(density):
    threshold = 100
    print("Current Crowd Density:", density)

    if density > threshold:
        print("ALERT: Overcrowding detected!")
        print("Action: Restrict entry / Redirect crowd")
    else:
        print("Status: Crowd is under control")

crowd_data = [60, 85, 120, 150]

for data in crowd_data:
    check_crowd(data)
    print("----------------------")