import sqlite3

conn = sqlite3.connect('portfolio_user.db')
c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
);
""")

c.execute("""
    CREATE TABLE IF NOT EXISTS portfolio (
        asset_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        asset_name TEXT,
        quantity REAL,
        buy_price REAL,
        FOREIGN KEY(user_id) REFERENCES users(id)
    )
""")
conn.commit()

c.execute("""
CREATE TABLE IF NOT EXISTS admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE,
    password TEXT
);
""")
c.execute("""
INSERT OR IGNORE INTO admin (username, password)
VALUES ('admin', 'admin123')
""")

conn.commit()

def admin_login():
    print("----------ADMIN LOGIN-----------")
    username = input("Enter admin username: ")
    password = input("Enter admin password: ")

    c.execute("SELECT * FROM admin WHERE username = ? AND password = ?", (username, password))
    admin = c.fetchone()

    if admin:
        print("Admin login successful")
        return True
    else:
        print("Invalid password or username")
        return False

def admin_view_all_assets():
    print("\n------ ALL USERS INVESTMENTS ------\n")
    c.execute("""
        SELECT portfolio.asset_id, users.username, portfolio.asset_name,
               portfolio.quantity, portfolio.buy_price
        FROM portfolio
        JOIN users ON portfolio.user_id = users.id
    """)
    for row in c.fetchall():
        print(row)

def admin_update_asset():
    asset_id = int(input("Enter asset ID to update: "))
    new_name = input("Enter new asset name: ")
    new_qty = float(input("Enter new quantity: "))
    new_price = float(input("Enter new buy price: "))

    c.execute("""
        UPDATE portfolio
        SET asset_name = ?, quantity = ?, buy_price = ?
        WHERE asset_id = ?
    """, (new_name, new_qty, new_price, asset_id))

    conn.commit()

    if c.rowcount > 0:
        print("Asset updated successfully")
    else:
        print("Asset not found")

def admin_delete_asset():
    asset_id = int(input("Enter asset ID to delete: "))

    c.execute("DELETE FROM portfolio WHERE asset_id = ?", (asset_id,))
    conn.commit()

    if c.rowcount > 0:
        print("Asset deleted successfully")
    else:
        print("Asset not found")


#Registration of the user
def register_user():
    print()
    print("----------------LETS START YOUR REGISTRATION-------------------------")
    print()
    U = input('Enter username: ')
    p1 = input('Enter password: ')
    p2 = input("confirm password: ")

    if p1 == p2:
        c.execute("""
            INSERT INTO users (username, password)
            VALUES (?,?);
            """, (U, p1))
        conn.commit()
        print("user created successfully")

    else:
        print("password does not match")



def login():
    print("----------LOGIN IN THE USER-----------")
    U = input('Enter username: ')
    p1 = input('Enter password: ')
    c.execute("SELECT * FROM users WHERE username =?  AND password = ?", (U, p1))
    user = c.fetchone()
    if user:
        print("Login successful")
        return user[0]  # Logged in user ID
    else:
        print("Login failed")
        return None



def add_asset(user_id):
    print()
    print("---------------LETS ADD THE ASSET INTO THE PORTFOLIO-----------------")
    print()
    name = input('Enter asset name: ')
    qty = int(input('Enter quantity of the asset: '))
    buy_price = float(input('Enter buy price of the asset: '))

    c.execute("""
    INSERT INTO portfolio(user_id, asset_name, quantity, buy_price)
    VALUES (?,?,?,?)
    """, (user_id, name, qty, buy_price))
    conn.commit()
    print("asset added successfully")


# List of the Asset
def view_assets(user_id):
    print()
    print("---------------LETS VIEW ASSETS---------------")
    print()
    c.execute("SELECT * FROM portfolio WHERE user_id = ?", (user_id,))
    for i in c.fetchall():
        print(i)


# update the asset
def update_asset(user_id):
    print()
    print("---------------UPDATE YOUR ASSET---------------")
    print()

    asset_id = int(input("Enter asset ID you want to update: "))

    new_name = input("Enter new asset name: ")
    new_qty = float(input("Enter new quantity: "))
    new_price = float(input("Enter new buy price: "))

    c.execute("""
        UPDATE portfolio
        SET asset_name = ?, quantity = ?, buy_price = ?
        WHERE asset_id = ? AND user_id = ?
    """, (new_name, new_qty, new_price, asset_id, user_id))

    conn.commit()

    if c.rowcount > 0:
        print("Asset updated successfully")
    else:
        print("Asset not found or not yours")


# Deletion of the asset
def delete_asset(user_id):
    print()
    print("---------------DELETE YOUR ASSET---------------")
    print()

    asset_id = int(input("Enter asset ID you want to delete: "))

    c.execute("DELETE FROM portfolio WHERE asset_id = ? AND user_id = ?", (asset_id, user_id))
    conn.commit()

    if c.rowcount > 0:
        print("Asset deleted successfully")
    else:
        print("Asset not found or not yours")


#  total portfolio value
def total_portfolio_value(user_id):
    print()
    print("---------------TOTAL PORTFOLIO VALUE---------------")
    print()

    c.execute("""
        SELECT quantity, buy_price FROM portfolio 
        WHERE user_id = ?
    """, (user_id,))

    assets = c.fetchall()

    total = 0
    for qty, price in assets:
        total += qty * price

    print("Your total investment value is:", total)


#  Profit or loss of a  asset
def profit_of_asset(user_id):
    print()
    print("---------------PROFIT OR LOSS FOR ASSET---------------")
    print()

    asset_id = int(input("Enter asset ID: "))

    c.execute("""
        SELECT asset_name, quantity, buy_price 
        FROM portfolio 
        WHERE asset_id = ? AND user_id = ?
    """, (asset_id, user_id))

    asset = c.fetchone()

    if asset:
        name, qty, buy_price = asset
        current_price = float(input("Enter current market price of asset: "))

        profit = (current_price - buy_price) * qty

        print(f"Asset Name: {name}")
        print("Profit/Loss =", profit)

    else:
        print("Asset not found or not yours")



while True:
    print("\n========= WELCOME TO PORTFOLIO MANAGEMENT SYSTEM =========")
    print("1 = Register User")
    print("2 = User Login")
    print("3 = Admin Login")
    print("4 = Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        register_user()

    elif choice == "2":
        user_id = login()
        if user_id:
            while True:
                print("\n------ USER MENU ------")
                print("1 = Add Asset")
                print("2 = View Assets")
                print("3 = Update Asset")
                print("4 = Delete Asset")
                print("5 = Total Portfolio Value")
                print("6 = Profit / Loss")
                print("7 = Logout")

                opt = input("Enter option: ")

                if opt == "1":
                    add_asset(user_id)
                elif opt == "2":
                    view_assets(user_id)
                elif opt == "3":
                    view_assets(user_id)
                    update_asset(user_id)
                elif opt == "4":
                    view_assets(user_id)
                    delete_asset(user_id)
                elif opt == "5":
                    total_portfolio_value(user_id)
                elif opt == "6":
                    view_assets(user_id)
                    profit_of_asset(user_id)
                elif opt == "7":
                    break
                else:
                    print("Invalid option")

    elif choice == "3":
        if admin_login():
            print("Admin logged in")
            while True:
                print("\n------ ADMIN MENU ------")
                print("1 = View All Investments")
                print("2 = Update Any Asset")
                print("3 = Delete Any Asset")
                print("4 = Logout")

                opt = input("Enter option: ")

                if opt == "1":
                    admin_view_all_assets()
                elif opt == "2":
                    admin_view_all_assets()
                    admin_update_asset()
                elif opt == "3":
                    admin_view_all_assets()
                    admin_delete_asset()
                elif opt == "4":
                    break
                else:
                    print("Invalid option")
        else:
            print("Admin login failed")

    elif choice == "4":
        print("Thank you for using Portfolio Management System")
        break
