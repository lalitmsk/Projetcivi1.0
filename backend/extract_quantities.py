import ifcopenshell
model = ifcopenshell.open(r"C:\Users\ASUS TUF\OneDrive\Documents\project 2.ifc")
quantity_data=[]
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
            if quantity.is_a()=="IfcQuantityLength":
                value=quantity.LengthValue
            elif quantity.is_a()=="IfcQuantityArea":
                value=quantity.AreaValue
            elif quantity.is_a()=="IfcQuantityVolume":
                value=quantity.VolumeValue
            else:
                value=None
            print(f"Quantity Name:{quantity.Name},Type:{quantity.is_a()},Value:{round(value,2) if value is not None else 'N/A'}")

        record = {
    "element_name": element.Name,
    "global_id": element.GlobalId,
    "quantity_set": quantity_set.Name,
    "quantity_name": quantity.Name,
    "quantity_type": quantity.is_a(),
    "value": value}


        quantity_data.append(record)
print("Total Quantity Records:", len(quantity_data))
for records in quantity_data[0:5]:
    print(records)
print("\nQuantity Type Summary:")

for quantity_type in set(
    record["quantity_type"] for record in quantity_data
):
    count = sum(
        1 for record in quantity_data
        if record["quantity_type"] == quantity_type
    )
    print(quantity_type, count)