from tkinter import *

root = Tk()
root.title("Bank System")

d_label = Label(
    text="Enter the amount you want to deposit or withdraw below and click the appropriate button.",
    font=('verdana', 12, 'bold'),
    fg='black',
    wraplength=500
)
d_label.grid(row=0, column=0, columnspan=5, pady=10)


class BankSystemGUI:
    def __init__(self):
        self.balance = 1000

        # Input field
        self.user_input = Entry(font=("verdana", 16, "bold"), width=7)
        self.user_input.grid(row=1, column=0, columnspan=5, pady=5)

        # Deposit button
        deposit_btn = Button(root, text="Deposit", command=self.deposit)
        deposit_btn.grid(row=2, column=0, pady=5, padx=5)

        # Withdraw button
        withdraw_btn = Button(root, text="Withdraw", command=self.withdraw)
        withdraw_btn.grid(row=2, column=1, pady=5, padx=5)

        # Balance display
        self.balance_label = Label(root, text=f"Balance: {self.balance}", font=("verdana", 12))
        self.balance_label.grid(row=3, column=0, columnspan=5, pady=10)

    def deposit(self):
        try:
            d_input = int(self.user_input.get())
            if d_input <= 0:
                self.balance_label.config(text="Enter a positive amount!")
            else:
                self.balance += d_input
                self.balance_label.config(text=f"Balance: {self.balance}")
        except ValueError:
            self.balance_label.config(text="Invalid input!")

    def withdraw(self):
        try:
            w_input = int(self.user_input.get())
            if w_input <= 0:
                self.balance_label.config(text="Enter a positive amount!")
            elif w_input > self.balance:
                self.balance_label.config(text="Insufficient funds!")
            else:
                self.balance -= w_input
                self.balance_label.config(text=f"Balance: {self.balance}")
        except ValueError:
            self.balance_label.config(text="Invalid input!")


bank = BankSystemGUI()

root.mainloop()
