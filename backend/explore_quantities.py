import ifcopenshell
model = ifcopenshell.open(r"C:\Users\ASUS TUF\OneDrive\Documents\project 2.ifc")
quantity_sets=model.by_type("IfcElementQuantity")
print("Total Quantity Sets:",len(quantity_sets))
first_set=quantity_sets[0]
print("First Quantity Set:")
