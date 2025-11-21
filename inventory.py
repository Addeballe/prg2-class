class Inventory:
    def __init__(self):
        self.items = []
        self.current_weight: int = 0
        self.limit: int = 20 

    def get_contents(self):
        return self.items
    
    def add_item(self, item):
        if self.current_weight + item.weight <= self.limit:
            self.items.append(item)
            self.current_weight += item.weight
            print(f"{item.name} added!")
        elif self.current_weight + item.weight > self.limit:
            print("You're too heavy!")
        else:
            print("Error")
        
    def remove_item(self, item_name: str):
        for stored_item in list(self.items):
            if stored_item.name == item_name:
                self.items.remove(stored_item)
                self.current_weight -= stored_item.weight
                print(f"{item_name} removed!")
                return True
        print("Item not found")
        return False
 
class Item:
    def __init__(self, name: str, weight: int, item_type = ""):
        self.name = name
        self.weight = weight
        self.item_type = item_type

player_inventory = Inventory()
player_inventory.add_item(Item("Longsword", 5, "Two-Handed_Sword"))
player_inventory.remove_item(input("What item to remove?"))
