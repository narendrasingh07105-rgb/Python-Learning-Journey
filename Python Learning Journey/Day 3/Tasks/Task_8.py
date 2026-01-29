import datetime

# Get current time
now = datetime.datetime.now()
hour = now.hour

# Greeting based on time
if 5 <= hour < 12:
    print("Good Morning Sir ☀️")
elif 12 <= hour < 17:
    print("Good Afternoon Sir 🌤️")
elif 17 <= hour < 21:
    print("Good Evening Sir 🌆")
else:
    print("Good Night Sir 🌙")
