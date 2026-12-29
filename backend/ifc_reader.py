import ifcopenshell
file_path="sample_projects/house.ifc"
model=ifcopenshell.open(C:\Users\ASUS TUF\OneDrive\Documents)
print("IFC file opened successfully")
print("IFC schema:"model.schema)
elements=model.by_type("IfcBuildingElement")
print("\nTotal building elements:",len(element))
for element in elements:
  print("\n--------------------")
  print("Name:",element.Name)
  print("Type:",element.is_a())
  print("Global ID:",element.GlobalID)
  print("Description:",element.Description)
