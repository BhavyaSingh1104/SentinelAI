import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

NUM_USERS = 100
LOGS_PER_USER = 100

countries = ["India", "USA", "Germany", "UK", "Japan"]
resources = [
    "Payroll",
    "HR Portal",
    "Finance DB",
    "Email",
    "CRM",
    "Source Code",
    "Production Server"
]
devices = ["Laptop", "Desktop", "Mobile"]

logs = []

department_resources = {
    "HR": ["HR Portal", "Employee Records"],
    "Finance": ["Payroll", "Finance DB"],
    "Engineering": ["GitLab", "Production Server", "Source Code"],
    "Sales": ["CRM", "Email"]
}

user_profiles = []

# Create user profiles
for i in range(NUM_USERS):

    department = random.choice(list(department_resources.keys()))

    profile = {
        "user": f"User_{i+1}",
        "country": random.choice(countries),
        "device": random.choice(["Laptop", "Desktop"]),
        "department": department,
        "login_hour": random.randint(8, 10)
    }

    user_profiles.append(profile)


# Generate normal behaviour
for profile in user_profiles:

    for _ in range(LOGS_PER_USER):

        day = random.randint(1, 28)

        minute = random.randint(0, 59)

        hour = profile["login_hour"] + random.randint(-1, 1)

        timestamp = datetime(
            2026,
            7,
            day,
            max(0, min(23, hour)),
            minute
        )

        resource = random.choice(
            department_resources[profile["department"]]
        )

        logs.append({

            "timestamp": timestamp,

            "entity_id": profile["user"],

            "entity_type": "user",

            "department": profile["department"],

            "country": profile["country"],

            "device": profile["device"],

            "resource": resource,

            "session_duration": random.randint(20, 90),

            "login_status": "Success",

            "label": "Normal"

        })

df = pd.DataFrame(logs)
attack_logs = []

for _ in range(200):

    profile = random.choice(user_profiles)

    attack = random.choice([
        "Impossible Travel",
        "Device Spoofing",
        "Brute Force",
        "Credential Stuffing",
        "Lateral Movement"
    ])

    timestamp = datetime(
        2026,
        7,
        random.randint(1, 28),
        random.randint(0, 23),
        random.randint(0, 59)
    )

    country = profile["country"]
    device = profile["device"]
    resource = random.choice(
        department_resources[profile["department"]]
    )
    status = "Success"
attack_logs = []

for _ in range(200):

    profile = random.choice(user_profiles)

    attack = random.choice([
        "Impossible Travel",
        "Device Spoofing",
        "Brute Force",
        "Credential Stuffing",
        "Lateral Movement"
    ])

    timestamp = datetime(
        2026,
        7,
        random.randint(1, 28),
        random.randint(0, 23),
        random.randint(0, 59)
    )

    resource = random.choice(
        department_resources[profile["department"]]
    )


    if attack == "Impossible Travel":

        # Normal Login
        attack_logs.append({

            "timestamp": timestamp,

            "entity_id": profile["user"],

            "entity_type": "user",

            "department": profile["department"],

            "country": profile["country"],

            "device": profile["device"],

            "resource": resource,

            "session_duration": random.randint(30, 90),

            "login_status": "Success",

            "label": "Normal"

        })

        attack_logs.append({

            "timestamp": timestamp + timedelta(minutes=8),

            "entity_id": profile["user"],

            "entity_type": "user",

            "department": profile["department"],

            "country": random.choice(
                [c for c in countries if c != profile["country"]]
            ),

            "device": profile["device"],

            "resource": resource,

            "session_duration": random.randint(5, 20),

            "login_status": "Success",

            "label": "Impossible Travel"

        })

        continue

    elif attack == "Brute Force":

        for i in range(5):

            attack_logs.append({

                "timestamp": timestamp + timedelta(seconds=i * 15),

                "entity_id": profile["user"],

                "entity_type": "user",

                "department": profile["department"],

                "country": profile["country"],

                "device": profile["device"],

                "resource": resource,

                "session_duration": 1,

                "login_status": "Failed",

                "label": "Brute Force"

            })

        attack_logs.append({

            "timestamp": timestamp + timedelta(minutes=2),

            "entity_id": profile["user"],

            "entity_type": "user",

            "department": profile["department"],

            "country": profile["country"],

            "device": profile["device"],

            "resource": resource,

            "session_duration": random.randint(20, 60),

            "login_status": "Success",

            "label": "Brute Force"

        })

        continue

    elif attack == "Device Spoofing":

        attack_logs.append({

            "timestamp": timestamp,

            "entity_id": profile["user"],

            "entity_type": "user",

            "department": profile["department"],

            "country": profile["country"],

            "device": "Unknown Device",

            "resource": resource,

            "session_duration": random.randint(5, 20),

            "login_status": "Success",

            "label": "Device Spoofing"

        })

    elif attack == "Credential Stuffing":

        attack_logs.append({

            "timestamp": timestamp,

            "entity_id": profile["user"],

            "entity_type": "user",

            "department": profile["department"],

            "country": profile["country"],

            "device": profile["device"],

            "resource": resource,

            "session_duration": 1,

            "login_status": "Failed",

            "label": "Credential Stuffing"

        })

    elif attack == "Lateral Movement":

        all_resources = [
            r
            for res in department_resources.values()
            for r in res
        ]

        outside_resources = [
            r
            for r in all_resources
            if r not in department_resources[profile["department"]]
        ]

        attack_logs.append({

            "timestamp": timestamp,

            "entity_id": profile["user"],

            "entity_type": "user",

            "department": profile["department"],

            "country": profile["country"],

            "device": profile["device"],

            "resource": random.choice(outside_resources),

            "session_duration": random.randint(5, 20),

            "login_status": "Success",

            "label": "Lateral Movement"

        })

attack_df = pd.DataFrame(attack_logs)

dataset = pd.concat([df, attack_df])

dataset = dataset.sample(frac=1).reset_index(drop=True)

dataset.to_csv("cyber_logs.csv", index=False)

print(dataset.head())

print()

print("Dataset Generated Successfully!")

print("Total Logs :", len(dataset))