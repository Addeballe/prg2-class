class Inventory:
    def __init__(self, ):
        self.items = []
        self.capacity: int = 20

    def get_contents(self):
        return self.items
    
    def add_item(self, item):
        if len(self.items) < self.capacity:
            self.items.append(item)
        else:
            return "Inventory full"

player_inventory = Inventory()
player_inventory.add_item("Shotgun")

print(player_inventory.get_contents())