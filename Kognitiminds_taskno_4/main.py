import pandas as pd
import re
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import os
import smtplib
#NOTE
'''
Before starting always remeber if you want to use existing data it should be named as leads.csv 
and it should have column like 
'name', 'email', 'phone', 'source'
and for sales data file name should be Sales.csv
and it should have column like 
'lead_email', 'product', 'amount', 'status', 'date'
If not present a new file will be made with these names and having the columns to 

'''


# Function to add a new lead with validation

def new_lead(data_set):
    # name checker
    while True:
        name = input("Enter the name: ")
        if name.strip().isnumeric():
            print("Name cannot be a number. Please enter a valid name.")
        elif not name.strip():
            print("Name cannot be empty.")
        else:
            break

    # email checker
    email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    while True:
        email = input("Enter the email: ")
        if not re.match(email_pattern, email.strip()):
            print("Invalid email. Please enter a valid email address.")
        elif email in data_set['email'].values:
            while True:
                choice = input("This email already exists. Add anyway? (y/n): ").strip().lower()
                if choice == 'y':
                    break
                elif choice == 'n':
                    email = None
                    break
                else:
                    print("Please enter 'y' or 'n'.")
            if email is None:
                continue
            else:
                break
        else:
            break

    # phone checker
    while True:
        phone = input("Enter the phone (10 digits): ").strip()
        if not phone.isdigit():
            print("Phone number should contain digits only.")
        elif len(phone) != 10:
            print("Phone number should be exactly 10 digits.")
        else:
            break

    # source checker
    while True:
        source = input("Enter the source: ")
        if source.strip() == '':
            print("Oops!!!, Source cannot be empty.")
        elif source.strip().isnumeric():
            print("Oops!!!, Source cannot be a number.")
        else:
            break

    # append row
    new_row = {'name': name, 'email': email, 'phone': phone, 'source': source}
    data_set.loc[len(data_set)] = new_row

    print("\nNew lead added\n")
    print(data_set.tail())



# Function to list leads

def list_existing_lead(data_set):
    if data_set.empty:
        print("No leads found.")
    elif len(data_set) > 20:
        while True:
            opinion = input("Dataset has more than 20 leads. Show all? (y/n): ").strip().lower()
            if opinion == 'y':
                print("\nDisplaying all leads:\n")
                print(data_set.to_string(index=False))
                break
            elif opinion == 'n':
                print("\nShowing first 10 leads:\n")
                print(data_set.head(10).to_string(index=False))
                break
            else:
                print("Invalid input. Please enter 'y' or 'n'.")
    else:
        print("\nDisplaying all leads:\n")
        print(data_set.to_string(index=False))



# Function to record sales (add/update)

def record_sales_data(sales_df, leads_df):
    def add_new_sale(sales_df, leads_df):
        if sales_df.empty:
            sales_df = pd.DataFrame(columns=["lead_email", "amount", "product", "status", "date"])
            print("Created new sales record DataFrame.")

        while True:
            email = input("Enter customer email: ").strip()
            if email not in leads_df['email'].values:
                print("Email not found in leads. Please enter a valid email.")
            else:
                break

        while True:
            amount = input("Enter sale amount: ").strip()
            if not amount.replace('.', '', 1).isdigit():
                print("Amount must be a number.")
            elif float(amount) <= 0:
                print("Amount must be greater than zero.")
            else:
                amount = float(amount)
                break

        while True:
            product = input("Enter product/service sold: ").strip()
            if product == '':
                print("Product/service cannot be empty.")
            else:
                break

        valid_statuses = ['Closed', 'Pending', 'Follow-up']
        while True:
            status = input("Enter sale status (Closed, Pending, Follow-up): ").strip().title()
            if status not in valid_statuses:
                print(f"Invalid status. Choose from {', '.join(valid_statuses)}.")
            else:
                break

        date_input = input("Enter sale date (YYYY-MM-DD) or press Enter for today: ").strip()
        if date_input == '':
            date = datetime.today().strftime('%Y-%m-%d')
        else:
            try:
                date = datetime.strptime(date_input, '%Y-%m-%d').strftime('%Y-%m-%d')
            except ValueError:
                print("Invalid date format. Using today's date.")
                date = datetime.today().strftime('%Y-%m-%d')

        new_sale = {"lead_email": email, "amount": amount, "product": product,
                    "status": status, "date": date}
        sales_df.loc[len(sales_df)] = new_sale

        print("\nSale recorded successfully!\n")
        print(sales_df.tail())
        return sales_df

    def update_existing_sale(sales_df, leads_df):
        if sales_df.empty:
            print("No sales records to update.")
            return sales_df

        print("\nCurrent sales records:")
        print(sales_df.reset_index().to_string(index=False))

        while True:
            try:
                row_idx = int(input("Enter the index number of the sale you want to update: "))
                if row_idx not in sales_df.index:
                    print("Invalid index. Please try again.")
                else:
                    break
            except ValueError:
                print("Please enter a valid number.")

        print("\nSelected sale record:")
        print(sales_df.loc[row_idx])

        print("\nAvailable fields to update:", ", ".join(sales_df.columns))
        while True:
            column = input("Enter the field name you want to update: ").strip()
            if column not in sales_df.columns:
                print("Invalid column name. Please try again.")
            else:
                break

        if column == "lead_email":
            while True:
                new_val = input("Enter new email: ").strip()
                if new_val not in leads_df['email'].values:
                    print("Email not found in leads. Please enter a valid email.")
                else:
                    break
        elif column == "amount":
            while True:
                new_val = input("Enter new amount: ").strip()
                if not new_val.replace('.', '', 1).isdigit():
                    print("Amount must be a number.")
                elif float(new_val) <= 0:
                    print("Amount must be greater than zero.")
                else:
                    new_val = float(new_val)
                    break
        elif column == "product":
            while True:
                new_val = input("Enter new product/service: ").strip()
                if new_val == '':
                    print("Column cannot be empty.")
                else:
                    break
        elif column == "status":
            valid_statuses = ['Closed', 'Pending', 'Follow-up']
            while True:
                new_val = input("Enter new status (Closed, Pending, Follow-up): ").strip().title()
                if new_val not in valid_statuses:
                    print(f"Invalid status. Choose from {', '.join(valid_statuses)}.")
                else:
                    break
        elif column == "date":
            while True:
                new_val = input("Enter new date (YYYY-MM-DD): ").strip()
                try:
                    new_val = datetime.strptime(new_val, '%Y-%m-%d').strftime('%Y-%m-%d')
                    break
                except ValueError:
                    print("Invalid date format. Please try again.")
        else:
            new_val = input(f"Enter new value for {column}: ")

        col_idx = sales_df.columns.get_loc(column)
        sales_df.iat[row_idx, col_idx] = new_val

        print("\nSale record updated successfully!\n")
        print(sales_df.loc[row_idx])
        return sales_df

    def record_sale(sales_df, leads_df):
        while True:
            print("\nWhat would you like to do?")
            print("1. Add new sale")
            print("2. Update existing sale")
            print("0. Cancel")
            choice = input("Enter your choice: ").strip()

            if choice == '1':
                sales_df = add_new_sale(sales_df, leads_df)
                break
            elif choice == '2':
                sales_df = update_existing_sale(sales_df, leads_df)
                break
            elif choice == '0':
                print("Cancelled.")
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 0.")
        return sales_df

    sales_df = record_sale(sales_df, leads_df)
    return sales_df


# Weekly Report 

def weekly_report(sales_df, leads_df, excel_filename='weekly_sales_report.xlsx'):
    if sales_df.empty:
        print("No sales data available to generate report.")
        return

    sales_df['date'] = pd.to_datetime(sales_df['date'])
    end_date = datetime.today()
    start_date = end_date - timedelta(days=6)
    weekly_sales = sales_df[(sales_df['date'] >= start_date) & (sales_df['date'] <= end_date)]

    if weekly_sales.empty:
        print("No sales in the last 7 days to report.")
        return

    total_sales = len(weekly_sales)
    total_revenue = weekly_sales['amount'].sum()
    top_products = weekly_sales.groupby('product')['amount'].sum().sort_values(ascending=False).head(5)
    top_customers = weekly_sales.groupby('lead_email')['amount'].sum().sort_values(ascending=False).head(5)

    with pd.ExcelWriter(excel_filename, engine='openpyxl') as writer:
        weekly_sales.to_excel(writer, sheet_name='Sales Data', index=False)
        summary_df = pd.DataFrame({'Metric': ['Total Sales', 'Total Revenue'],
                                   'Value': [total_sales, total_revenue]})
        summary_df.to_excel(writer, sheet_name='Summary', index=False)
        top_products.to_frame('Total Sales Amount').to_excel(writer, sheet_name='Top Products')
        top_customers.to_frame('Total Purchase Amount').to_excel(writer, sheet_name='Top Customers')

    print(f"Excel report saved as '{excel_filename}'")

    plt.figure(figsize=(10, 5))
    plt.subplot(1, 2, 1)
    top_products.plot(kind='bar', color='skyblue')
    plt.title('Top 5 Products (Revenue)')
    plt.ylabel('Sales Amount')
    plt.xlabel('Product')

    plt.subplot(1, 2, 2)
    top_customers.plot(kind='bar', color='orange')
    plt.title('Top 5 Customers (Revenue)')
    plt.ylabel('Purchase Amount')
    plt.xlabel('Customer Email')

    plt.tight_layout()
    chart_file = 'weekly_sales_charts.png'
    plt.savefig(chart_file)
    plt.close()
    print(f"Sales charts saved as '{chart_file}'")



# Function to send bulk emails

def send_bulk_emails():
    templates = {
        "Welcome": "Subject: Welcome!\n\nHi {name},\nWelcome aboard! We're excited to have you.\nYour role: {post}\n\nBest regards,\nYour Company",
        "Thank you": "Subject: Thank You!\n\nHi {name},\nThank you for your support.\nYour role: {post}\n\nCheers,\nYour Company"
    }

    try:
        file_name = input("Enter the customers_leads CSV file name (with path if not in current folder): ").strip()
        input_file = os.path.join(os.getcwd(), file_name)
        customers = pd.read_csv(input_file)

        required_columns = ['Name', 'Email', 'Job Title']
        missing_cols = [col for col in required_columns if col not in customers.columns]
        if missing_cols:
            raise KeyError(f"Missing columns in the CSV file: {', '.join(missing_cols)}")

        print("Loaded customers:\n", customers["Name"].to_list())
    except FileNotFoundError:
        print("File not found. Please check the file name and path.")
        return
    except KeyError as e:
        print(f"Error: {e}")
        return
    except Exception as e:
        print(f"Unexpected error: {e}")
        return

    if len(customers) > 500:            #Limits only 500 email can be send per day by normal account
        print("Your list contains more than 500 records. Gmail free accounts allow max 500/day.")
        return

    print("What kind of email do you want to send?")
    while True:
        try:
            option = int(input("Choose:\n1. Welcome\n2. Thank you\nEnter your choice (1 or 2): "))
            if option == 1:
                option = "Welcome"
                break
            elif option == 2:
                option = "Thank you"
                break
            else:
                print("Invalid input. Please enter 1 or 2.")
        except ValueError:
            print("Please enter a valid number (1 or 2).")

    sender_email = input("Enter your email: ").strip()
    app_password = input("Enter your app password: ").strip()

    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, app_password)
        print("Login successful!\nStarting to send emails...")
    except smtplib.SMTPAuthenticationError:
        print("Invalid email or password. Please try again.")
        return
    except Exception as e:
        print(f"Failed to connect to SMTP server: {e}")
        return

    log_file = "email_log.txt"
    with open(log_file, 'a') as log:
        for idx, row in customers.iterrows():
            name = row['Name']
            email = row['Email']
            post = row['Job Title']
            message = templates[option].format(name=name, post=post)
            try:
                server.sendmail(sender_email, email, message)
                print(f"Sent to {name} at {email}")
                log.write(f"{idx+1}. Sent to {name} at {email}\n")
            except Exception as e:
                print(f"Failed to send email to {email}: {e}")
                log.write(f"{idx+1}. Failed to send to {email}: {e}\n")

    server.quit()
    print(f"\nAll emails processed. Log saved to '{log_file}'")



# Main Menu

def main():

    try:
        leads_df = pd.read_csv('leads.csv')
    except FileNotFoundError:
        leads_df = pd.DataFrame(columns=['name', 'email', 'phone', 'source'])

    try:
        sales_df = pd.read_csv('sales.csv')
    except FileNotFoundError:
        sales_df = pd.DataFrame(columns=['lead_email', 'product', 'amount', 'status', 'date'])

    while True:
        print("\n=== Mini CRM Menu ===")
        print("1. Add new lead")
        print("2. List existing leads")
        print("3. Record sales data")
        print("4. Generate weekly report")
        print("5. Send bulk emails")
        print("6. Exit")

        choice = input("Choose an option: ").strip()

        if choice == '1':
            new_lead(leads_df)
            leads_df.to_csv('leads.csv', index=False)
        elif choice == '2':
            list_existing_lead(leads_df)
        elif choice == '3':
            sales_df = record_sales_data(sales_df, leads_df)
            sales_df.to_csv('sales.csv', index=False)
        elif choice == '4':
            weekly_report(sales_df, leads_df)
        elif choice == '5':
            send_bulk_emails()
        elif choice == '6':
            print("Exiting. Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")



# Entry Point

if __name__ == "__main__":
    main()


#   Version 1.0