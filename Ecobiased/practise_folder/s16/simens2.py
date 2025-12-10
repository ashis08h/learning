class ShowItemLocation:

    def __init__(self, item, location):
        self.item = item
        self.location = location

    def info(self):
        return f"My item is {self.item} and my location is {self.location}"


class FetchItemLocation(ShowItemLocation):

    def __init__(self, item_location):
        super().__init__(item_location.split("_")[0], item_location.split("_")[1])


sil = ShowItemLocation("ITEM1", "LOCATION1")
print(sil.info())

fil = FetchItemLocation("ITEM2_LOCATION2")
print(fil.info())