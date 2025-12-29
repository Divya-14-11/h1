attendance = float(input("Enter your attendance percentage: "))

if attendance > 75:
        print("You are eligible based on attendance.")
else:
       
        medical_cause = input("Do you have any medical cause? (yes/no): ")

       
        if medical_cause == "yes" or medical_cause == "YES" or medical_cause == "Yes":
            print("You are eligible due to medical cause.")
        else:
            print("You are not eligible.")
