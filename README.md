===============================================
             PassGenX - Custom Password Generator
===============================================

PassGenX is a versatile password generation tool that creates strong, customizable, and realistic password lists based on various personal inputs. It uses information such as names, nicknames, phone numbers, dates of birth, vehicle numbers, and custom special characters to generate password combinations.

===============================================
Features:
===============================================
- **Customizable Inputs**:
  - First Name, Nickname, Last Name
  - Partner Name and Partner Nickname
  - Phone Number (First 4 and Last 4 digits)
  - Date of Birth (Your DOB, Partner's DOB, and Child's DOB)
  - Vehicle Number
  - Child's Name
  - Special Characters (e.g., @#$)

- **Password Generation Patterns**:
  - Name-based combinations
  - Nickname-based combinations
  - Reverse names and nicknames
  - Case variations (Lower, Upper, Capitalized, Mixed Case)
  - Phone number-based passwords (First 4 and Last 4 digits)
  - Date of Birth (DOB) fragments (e.g., DD, MM, YYYY, YY)
  - Special characters included in combinations

- **Output**:
  - Passwords are written to a text file in the format `firstname_passwords.txt`
  - Each generated password is unique, with no duplicates
  - Thousands of realistic password combinations are generated

===============================================
Installation and Usage:
===============================================
1. **Download or Clone** the repository containing `PassGenX.py` to your local machine.

2. **Install Python** (if not already installed):
   - [Download Python](https://www.python.org/downloads/)
   - Ensure Python 3.7+ is installed

3. **Run the Script**:
   - Open a terminal or command prompt
   - Navigate to the directory where `PassGenX.py` is located
   - Run the script by typing:
     ```
     python PassGenX.py
     ```

4. **Input Required Information**:
   - The script will prompt you for the following details:
     - First Name
     - Nickname
     - Last Name
     - Phone Number
     - Partner Name and Nickname
     - Your Date of Birth (DDMMYYYY)
     - Partner's Date of Birth (DDMMYYYY)
     - Vehicle Number
     - Child's Name
     - Child's Date of Birth (DDMMYYYY)
     - Special Characters (optional)

5. **Output**:
   - The script will generate a `.txt` file named `firstname_passwords.txt` in the same directory
   - This file will contain all the generated password combinations based on the inputs

===============================================
Example Passwords Generated:
===============================================
- john@4321
- Johnny#9876
- ynnhoJ@4321
- Baby@1998
- ybaB#9876
- PartnerNick@2000
- nick@4321
- dlihc@1995
- john$9876
- dlihc@4321

===============================================
Customization:
===============================================
The following customizations can be easily added:
- Leetspeak (e.g., a = @, e = 3, s = $)
- Minimum/Maximum Password Length
- Strong-Only Password Filter
- Separate Files for Strong/Weak Passwords
- Password Generation based on specific patterns
- CLI Flags (Command-line Arguments)

You can customize the code to add new features or tweak the existing ones based on your needs.

===============================================
License:
===============================================
This tool is open-source and free to use for personal or commercial purposes. Please feel free to contribute and improve this tool.

===============================================
Contact:
===============================================
For questions or issues, please contact the developer at: 
@iamharshkr

===============================================
