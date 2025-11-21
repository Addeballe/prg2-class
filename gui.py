import tkinter
from inventory import Inventory, Item
inventory = Inventory()
main = tkinter.Tk()
main.geometry("3060x1080")
label = tkinter.Label(main, text = "AAAAAA")
label.pack()
inputbox = tkinter.Entry(main)
inputbox.pack(pady=20)

def log(event = None):
    for item in inventory.get_contents():
        textbox.inser(tkinter.End, item.name + "\n")
def add(event = None):
    itemName = inputbox.get()
    itemWeight = 5
    itemType = "Two_handed"
    inventory.add_item(Item(itemName, itemWeight, itemType))
    moj = Item("grunkla", 4, "mpoj")

button = tkinter.Button(main, text="Add Item", command = add)
button.pack(pady=20)

textbox = tkinter.Text(main, height = 10)
textbox.pack(pady=20)

main.mainloop()