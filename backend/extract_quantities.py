import ifcopenshell
model = ifcopenshell.open(r"C:\Users\ASUS TUF\OneDrive\Documents\project 2.ifc")
elements=model.by_type("IfcBuildingElement")
print("Total Elements:",len(elements))
for element in elements[0:5]:
    print(f"Name:{element.Name},Type:{element.is_a()},GlobalId:{element.GlobalId}")
relationships=model.by_type("IfcRelDefinesByProperties")
print("Total Relationships:",len(relationships))
for relation in relationships:
    quantity_set=relation.RelatingPropertyDefinition
    if quantity_set.is_a("IfcElementQuantity"):
        for element in relation.RelatedObjects:
            print(f"Name:{element.Name},Type:{element.is_a()}")
        for quantity in quantity_set.Quantities:
            print(f"Quantity Name:{quantity.Name},Quantity Type:{quantity.is_a()}")
