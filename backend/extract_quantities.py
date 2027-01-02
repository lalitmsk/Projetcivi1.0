import ifcopenshell
import pandas as pd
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
            for quantity in quantity_set.Quantities:
                  if quantity.is_a()=="IfcQuantityLength":
                     value=quantity.LengthValue
                  elif quantity.is_a()=="IfcQuantityArea":
                    value=quantity.AreaValue
                  elif quantity.is_a()=="IfcQuantityVolume":
                    value=quantity.VolumeValue
                  elif quantity.is_a()=="IfcPhysicalComplexQuantity":
                    for sub_quantity in quantity.HasQuantities:
                        sub_value= sub_quantity.LengthValue
                        if sub_quantity.is_a()=="IfcQuantityLength":
                            sub_value=sub_quantity.LengthValue
                        elif sub_quantity.is_a()=="IfcQuantityArea":
                            sub_value=sub_quantity.AreaValue
                        elif sub_quantity.is_a()=="IfcQuantityVolume":
                            sub_value=sub_quantity.VolumeValue
                        
                        record = {
                                 "Element_name": element.Name,
                                 "Global_id": element.GlobalId,
                                 "Quantity_set": quantity_set.Name,
                                 "Quantity_name": quantity.Name,
                                 "Quantity_type": quantity.is_a(),
                                 "Value": sub_value
                                 }
                        quantity_data.append(record)
                        print(f"Complex Quantity Records: {quantity.Name},Sub Quantity:{sub_quantity.Name},Value:{sub_value}")
                        continue
                        record={
                                      "Element_name": element.Name,
                                      "Global_id": element.GlobalId,
                                      "Quantity_set": quantity_set.Name,
                                      "Quantity_name": quantity.Name,
                                      "Quantity_type": quantity.is_a(),
                                      "Parent_complex_quantity": None,
                                      "Value": value
                                  }
                        quantity_data.append(record)
                        print(
                                      f"Quantity Name:{quantity.Name}"
                                      f"Quantity Type:{quantity.is_a()}"
                                      f"Value:{round(value, 2) if value is not None else 'N/A'}"
                                  )
print("\nTotal Quantity Records:", len(quantity_data))
for records in quantity_data[0:5]:
    print(records)
    print("\nQuantity Type Summary:")

for quantity_type in set(
    record["Quantity_type"] for record in quantity_data
):
    count = sum(
        1 for record in quantity_data
        if record["Quantity_type"] == quantity_type
    )
    print(quantity_type, count)
    print("\nFirst 10 Extracted Records:")
    for record in quantity_data[0:10]:
        print(record)
    print("\nAll Quantity Types:")
    for record in quantity_data:
        print(record["Quantity_type"])
    df=pd.DataFrame(quantity_data)
    df.to_csv("quantity_data.csv",index=False)
        
