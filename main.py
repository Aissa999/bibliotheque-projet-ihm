import tkinter as tk
from Model import Model
from View import View
from Controller import Controller


def main():
    root = tk.Tk()
    model = Model()
    view = View(root)
    Controller(model, view)
    root.mainloop()


if __name__ == "__main__":
    main()
