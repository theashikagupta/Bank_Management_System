import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"
    data = []

    # Load data if exists
    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.load(fs)
        else:
            print("No database found, starting fresh...")
    except Exception as err:
        print(f"Error loading data: {err}")

    @classmethod
    def __update(cls):
        with open(cls.database, "w") as fs:
            json.dump(cls.data, fs, indent=4)

    @classmethod
    def __accountgenerate(cls):
        chars = random.choices(string.ascii_letters, k=3) + \
                random.choices(string.digits, k=3) + \
                random.choices("!@#$%^&*", k=1)
        random.shuffle(chars)
        return "".join(chars)

    @classmethod
    def __get_user(cls, accnumber, pin):
        return next((i for i in cls.data if i["accountNo."] == accnumber and i["pin"] == pin), None)

    # ---------------- Methods with parameters ----------------
    def Createaccount(self, name, age, email, pin):
        if age < 18:
            return "❌ Age must be 18 or older."
        if len(pin) != 4 or not pin.isdigit():
            return "❌ PIN must be exactly 4 digits."

        info = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "accountNo.": Bank.__accountgenerate(),
            "balance": 0
        }

        Bank.data.append(info)
        Bank.__update()
        return info

    def depositmoney(self, accnumber, pin, amount):
        user = Bank.__get_user(accnumber, pin)
        if not user:
            return "❌ No account found."

        if 0 < amount <= 10000:
            user["balance"] += amount
            Bank.__update()
            return "✅ Amount deposited successfully!"
        return "❌ Invalid amount. Deposit should be between 1 and 10000."

    def withdrawmoney(self, accnumber, pin, amount):
        user = Bank.__get_user(accnumber, pin)
        if not user:
            return "❌ No account found."

        if amount <= user["balance"]:
            user["balance"] -= amount
            Bank.__update()
            return "✅ Amount withdrawn successfully!"
        return "❌ Insufficient balance."

    def showdetails(self, accnumber, pin):
        user = Bank.__get_user(accnumber, pin)
        if not user:
            return "❌ No account found."
        return user

    def updatedetails(self, accnumber, pin, new_name, new_email, new_pin):
        user = Bank.__get_user(accnumber, pin)
        if not user:
            return "❌ No account found."

        if new_name:
            user["name"] = new_name
        if new_email:
            user["email"] = new_email
        if new_pin and (len(new_pin) == 4 and new_pin.isdigit()):
            user["pin"] = int(new_pin)

        Bank.__update()
        return "✅ Details updated successfully!"

    def Delete(self, accnumber, pin):
        user = Bank.__get_user(accnumber, pin)
        if not user:
            return "❌ No account found."

        Bank.data.remove(user)
        Bank.__update()
        return "✅ Account deleted successfully."
