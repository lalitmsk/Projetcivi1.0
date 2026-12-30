import ifcopenshell
model = ifcopenshell.open(r"C:\Users\ASUS TUF\OneDrive\Documents\project 2.ifc")
quantity_sets=model.by_type("IfcElementQuantity")
print("Total Quantity Sets:",len(quantity_sets))
first_set=quantity_sets[0]
print("Quantity Set Name:", first_set.Name)
print("\nQuantities Details:")
for quantity in first_set.Quantities:
    print(f"Name: {quantity.Name},Type: {quantity.is_a()}")
print("\nQuantity Length:")
for quantity in first_set.Quantities:
    if quantity.is_a() == "IfcQuantityLength":
        print(f"Name: {quantity.Name}, Length Value: {quantity.LengthValue}")
print("\nQuantity Area:")
for quantity in first_set.Quantities:
    if quantity.is_a()=="IfcQuantityArea":
        print(f"Name: {quantity.Name}, Area Value: {quantity.AreaValue}")
print("\nQuantity Volume:")
for quantity in first_set.Quantities:
    if quantity.is_a()=="IfcQuantityVolume":
        print(f"Name:{quantity.Name},Volume Value:{quantity.VolumeValue}")