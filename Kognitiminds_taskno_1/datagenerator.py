#only purpose is to generate data to work on
import pandas as pd
data = {
    "Name": [
        "John Smith", "Sarah Johnson", "Emily Davis", "Rachel Green", "Monica Geller",
        "Chandler Bing", "Phoebe Buffay", "Joey Tribbiani", "Tony Stark", "Clark Kent",
        "Diana Prince", "Barry Allen", "Hal Jordan", "Lex Luthor"
    ],
    "Email": [
        "john.smith@example.com", "sarah.johnson@marketingworld.com", "emily.davis@example.com",
        "rachel.green@example.com", "monica@cleaning.com", "chandler.bing@example.com",
        "phoebe@example.com", "joey@actor.com", "tony.stark@starkindustries.com",
        "clark.kent@example.com", "diana@example.com", "barry.allen@example.com",
        "hal.jordan@example.com", "lex@evil.com"
    ],
    "ContactNumber": [
        "123-456-7890", "987-654-3210", "555-444-3333", "444-555-6666", "777-888-9999",
        "000-111-2222", "333-444-5555", "888-999-0000", "101-202-3030", "606-505-4040",
        "111-111-1111", "222-222-2222", "333-333-3333", "444-444-4444"
    ],
    "Source": [
        "TechNova", "MarketingWorld", "DesignPro", "FashionCorp", "Spotless",
        "FunnyCorp", "MusicLife", "Hollywood Inc", "Stark Industries", "Daily Planet",
        "Themyscira", "Central Labs", "Air Force", "LuthorCorp"
    ],
    "Job Title": [
        "Product Manager", "Sales Director", "UI Designer", "Brand Manager", "Manager",
        "Copywriter", "Musician", "Actor", "CEO", "Reporter",
        "Ambassador", "Scientist", "Pilot", "Founder"
    ],
    # Added date column: distributed over a range of recent dates for example
    "Date": [
        "2025-09-21", "2025-09-21", "2025-09-22", "2025-09-22", "2025-09-23",
        "2025-09-23", "2025-09-24", "2025-09-24", "2025-09-25", "2025-09-25",
        "2025-09-25", "2025-09-26", "2025-09-26", "2025-09-27"
    ]
}

df = pd.DataFrame(data)

# If you want, you


#Comverting Dataframe to .csv file 
df.to_csv(r"C:\Users\chaya\Desktop\internship tasks\Python developer\Task 1\company_leads.csv", index = False)
