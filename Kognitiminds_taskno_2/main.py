import pandas  as pd 
import smtplib 
import os
templates = {
    "Welcome": """Subject: Welcome to Our Service

Hi {name},

Thanks for joining us! We're excited to have you.

Best regards,
{post}  
Your Company""",

    "Thank you": """Subject: Thank You from Our Team

Hi {name},

We appreciate your business. Thank you for choosing us!

Warm wishes,  
Your Company
{post}"""

}


try:
    new_data = input("Enter the customers_leads file: ").strip()
    input_file = os.path.join(os.getcwd(), new_data)
    customers = pd.read_csv(input_file)
    
    
    #### keyword error handling when column name don't match
    
    required_columns = ['Name', 'Email', 'Job Title']
    missing_cols = [col for col in required_columns if col not in customers.columns]
    if missing_cols:
        raise KeyError(f"Missing columns in the CSV file: {', '.join(missing_cols)}")

    print("Customers name are:", customers["Name"])

except FileNotFoundError:
    new_data = input("File can't be found. Please input the file name with full address: ").strip()
    customers = pd.read_csv(new_data)
    required_columns = ['Name', 'Email', 'Job Title']
    missing_cols = [col for col in required_columns if col not in customers.columns]
    if missing_cols:
        raise KeyError(f"Missing columns in the CSV file: {', '.join(missing_cols)}")
    
    
    print("Customers name are:\n", customers["Name"])
except KeyError as e:
    print(f"Error: {e}")
    print("Please make sure your CSV file contains all required columns: Name, Email, Job Title.")
    exit()

print("Before running the script don't forgot to create a app possword(temporary password) through \n ==> Google Account website \n")


# if len(customers)>500:
#     print("As your list is having more than 500 customers details we can only send mails to less than 500 employees because Google allowed only 500 mail per day")
#     print("Unfortunately try next Day !!!")

                ###### NOTE ########
#For grammer i use chat gpt if you don't mind otherwise above code is also correct

if len(customers) > 500:
    print("⚠️ Your list contains more than 500 customer records.")
    print("Gmail allows sending emails to a maximum of 500 recipients per day for free accounts.")
    print("Please try again tomorrow to avoid reaching the daily limit.")
    exit()

#Email and Password information gathering
print("What kind of email do you want to send?")

while True:
    try:
        option = int(input("Currently we have 2 types:\n 1. Welcome \n 2. Thank you \n(Unfortunately, custom emails aren't supported for now)\nEnter your choice (1 or 2): "))
        if option == 1:
            option = "Welcome"
            break
        elif option == 2:
            option = "Thank you"
            break
        else:
            print("Invalid input. Please enter 1 or 2.\n")
    except ValueError:
        print("Please enter a valid number (1 or 2).\n")






Email = input("Enter the email :").strip()  
app_password = input("Enter the app Password for the sender's mail :")


#Starting of sending mail 

try:
    smt = smtplib.SMTP("smtp.gmail.com", 587)           #Connecting to the server of gmail

    smt.starttls()                                      #Encoding the email
    smt.login(Email,app_password)                       #Add a new app password or ask user to enter it 
    print("Login Successful")
except smtplib.SMTPAuthenticationError:
    print("Invalid Email Id or password , please try again.\n")
    exit()


for i in range(len(customers)):
    name = customers['Name'][i]                     #Here if your column names are different please change it here
    email = customers['Email'][i]                   #customer['Enter Your column name here please ']
    post = customers['Job Title'][i]
    message = templates[option].format(name=name , post = post )
    #want to change template just change templates["Thank you"] ==> templates["Welcome"]

    smt.sendmail(Email, email, message)

    with open(r"C:\Users\chaya\Desktop\internship tasks\Python developer\Task 2\email_log.txt",'a') as file:
        file.write(f"{i+1}. Sent to {name} at {email}\n")

    print(f"Sent to {name} at {email}")
smt.quit()


