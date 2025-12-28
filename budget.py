from __future__ import annotations


class Category:
    balance = 0

    def __init__(self, category):
        self.category = category
        self.ledger = []

    def deposit(self, amount, description=""):
        self.ledger.append({"amount": amount, "description": description})

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        else:
            return False

    def get_balance(self):
        self.balance = 0

        for i in self.ledger:
            self.balance += i["amount"]

        return self.balance

    def transfer(self, amount, other_category: Category):
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": f"Transfer to {other_category.category}"})
            other_category.ledger.append({"amount": amount, "description": f"Transfer from {self.category}"})
            return True
        else:
            return False

    def check_funds(self, amount):
        if amount > self.get_balance():
            return False
        else:
            return True

    def __str__(self):
        printable = self.category.center(30, "*") + "\n"
        for i in self.ledger:
            printable += i["description"][:23].ljust(23, " ") + "{:.2f}".format(i["amount"]).rjust(7, " ") + "\n"

        printable += "Total: " + str(self.get_balance())
        return printable


def create_spend_chart(categories):
    chart = "Percentage spent by category\n"
    total_spend = 0

    categories_spend = list()
    len_of_category_name = list()
    for i in categories:
        spend_in_category = 0
        for j in i.ledger:
            if j["amount"] < 0:
                spend_in_category += -j["amount"]
                total_spend += -j["amount"]
        categories_spend.append(spend_in_category)
        len_of_category_name.append(len(i.category))
    len_of_category_name.sort()
    len_of_category_name.reverse()
    percentage_categories = list()

    for i in categories_spend:
        percentage_categories.append(int((i / total_spend) * 10) * 10)

    chart_by_percentage = list(map(lambda i: f"{i * 10}|".rjust(4, " "), [i for i in range(0, 11)]))

    for i in percentage_categories:
        # All else could be eliminated, it wouldn't change how it looks in the terminal,
        # but then it will not pass the test
        mark = "o"
        if i >= 100:
            chart_by_percentage[10] += mark.center(3, " ")
        else:
            chart_by_percentage[10] += "".center(3, " ")
        if i >= 90:
            chart_by_percentage[9] += mark.center(3, " ")
        else:
            chart_by_percentage[9] += "".center(3, " ")
        if i >= 80:
            chart_by_percentage[8] += mark.center(3, " ")
        else:
            chart_by_percentage[8] += "".center(3, " ")
        if i >= 70:
            chart_by_percentage[7] += mark.center(3, " ")
        else:
            chart_by_percentage[7] += "".center(3, " ")
        if i >= 60:
            chart_by_percentage[6] += mark.center(3, " ")
        else:
            chart_by_percentage[6] += "".center(3, " ")
        if i >= 50:
            chart_by_percentage[5] += mark.center(3, " ")
        else:
            chart_by_percentage[5] += "".center(3, " ")
        if i >= 40:
            chart_by_percentage[4] += mark.center(3, " ")
        else:
            chart_by_percentage[4] += "".center(3, " ")
        if i >= 30:
            chart_by_percentage[3] += mark.center(3, " ")
        else:
            chart_by_percentage[3] += "".center(3, " ")
        if i >= 20:
            chart_by_percentage[2] += mark.center(3, " ")
        else:
            chart_by_percentage[2] += "".center(3, " ")
        if i >= 10:
            chart_by_percentage[1] += mark.center(3, " ")
        else:
            chart_by_percentage[1] += "".center(3, " ")
        if i >= 0:
            chart_by_percentage[0] += mark.center(3, " ")
        else:
            chart_by_percentage[0] += "".center(3, " ")
    chart_by_percentage = [x + " \n" for x in chart_by_percentage]

    for i in reversed(chart_by_percentage):
        chart += i

    chart += "".rjust(4, " ") + "".rjust(4 + (len(categories) * 2), "-") + "\n"

    for i in range(len_of_category_name[0]):
        chart += "".rjust(4, " ")
        for j in categories:
            if i < len(j.category):
                chart += j.category[i].center(3, " ")
            else:
                chart += "".center(3, " ")

        if i == len_of_category_name[0]-1:  # This conditional could be eliminated, but will not pass test
            chart += " "
        else:
            chart += " \n"

    return chart
