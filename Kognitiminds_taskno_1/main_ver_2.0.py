import os
import pandas as pd
import re

#  All the functions needed here 

#Task 1: Remove duplicates 

def remove_Duplicates(data_set):
    df_clean = data_set.drop_duplicates()
    return df_clean

#Task 2: Checking Email validation
def Email_validation(data_set):
    
    # data_set['Email'].dropna()
    email_pattern = re.compile(r'^[\w\.-]+@[\w\.-]+\.\w{2,}$')
    data_set.loc[:, 'Email'] = data_set['Email'].fillna('') # Replace NaN with empty string
    df_valid_emails = data_set[data_set['Email'].apply(lambda email: bool(email_pattern.match(email)))]
    return df_valid_emails.reset_index(drop = True)


#Task 3: Converting them into new csv 
def csv_convertor(data_set, name):
    data_set.to_csv(name , index = False)
    print(f"CSV saved successfully at: {name}")
#Part 2 of Task 1: Report generator 

def generate_leads_report(df):
    # Ensure Date column is datetime
    df['Date'] = pd.to_datetime(df['Date'])

    # Daily leads count
    daily_leads = df.groupby(df['Date'].dt.date).size().reset_index(name='Lead Count')
    daily_leads.rename(columns={'Date': 'Day'}, inplace=True)

    # Weekly leads count
    weekly_leads = df.resample('W-Mon', on='Date').size().reset_index(name='Lead Count')
    weekly_leads['Week Start'] = weekly_leads['Date'].dt.strftime('%Y-%m-%d')
    weekly_leads.drop('Date', axis=1, inplace=True)

    # Unique customers by Email
    unique_customers = df.drop_duplicates(subset='Email')[['Name', 'Email', 'ContactNumber', 'Source', 'Date']]
    unique_customers.sort_values(by='Name', inplace=True)

    # Export to Excel with multiple sheets
    with pd.ExcelWriter('leads_report.xlsx', engine='openpyxl') as writer:
        daily_leads.to_excel(writer, sheet_name='Daily Leads', index=False)
        weekly_leads.to_excel(writer, sheet_name='Weekly Leads', index=False)
        unique_customers.to_excel(writer, sheet_name='Unique Customers', index=False)

    print("leads_report.xlsx has been created with:")
    print("- Daily Leads")
    print("- Weekly Leads")
    print("- Unique Customers")

def main():
    
#Main Operation Start from here

# here user don't need to enter full path just need the file name 
# os module will search it and find the path automatically if file already present in the same directory 

    while True:
        try:
            filename = input("Enter CSV file name (e.g. company_leads.csv): ").strip()
            filepath = os.path.join(os.getcwd(), filename)
            data = pd.read_csv(filepath)
            
            # Check required columns immediately after reading CSV
            required_columns = ['Name', 'Email', 'ContactNumber', 'Source', 'Date']
            missing_cols = [col for col in required_columns if col not in data.columns]
            if missing_cols:
                raise KeyError(f"Missing columns in the CSV file: {', '.join(missing_cols)}")

            break  # Only break if file read & columns are valid

        except FileNotFoundError:
            print("File not found. Try again or provide the full path.")
        except pd.errors.EmptyDataError:
            print("File is empty or corrupted.")
        except KeyError as e:
            print(f"Error: {e}")
            print("Please make sure your CSV file contains all required columns.")
            exit()  # Exit immediately because can't proceed without columns
        except Exception as e:
            print(f"An error occurred: {e}")










        #SHOWING DATA TO USERS ===============================================================




    print("RAW DATA")
    print(data)                                 #Showing the raw data without any operations



    cleaned_data = remove_Duplicates(data)      #Removing duplicates
    cleaned_data_2 = Email_validation(cleaned_data) #Removing Entries with invalid format of Email address 


        #Converting the custom and cleaned data back to csv format 

    while True:
        opinion = input("Any custom name for the report? (y/n): ").strip().lower()

        if opinion == 'y':
            cus_name = input("Enter the custom name please: ").strip()
            csv_convertor(cleaned_data_2, fr"C:\Users\chaya\Desktop\internship tasks\Python developer\Task 1\{cus_name}")
            break  # valid input handled, exit loop

        elif opinion == 'n':
            csv_convertor(cleaned_data_2, r"C:\Users\chaya\Desktop\internship tasks\Python developer\Task 1\clean_customers.csv")
            break  # valid input handled, exit loop

        else:
            print("Invalid input. Please enter 'y' or 'n'. Try again.")



    generate_leads_report(cleaned_data_2)

if __name__ == '__main__':
    main()

#Developer corner 


# Write a Python script to read company leads (CSV format) and:

# Validate emails

# Remove duplicate entries

# Save clean data into clean_customers.csv