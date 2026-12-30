import ifcopenshell
file_path=r"C:\Users\ASUS TUF\OneDrive\Documents\project 2.ifc"
model=ifcopenshell.open(file_path)
print("IFC file opened successfully")
print("IFC schema:",model.schema)
elements=model.by_type("IfcBuildingElement")
print("\nTotal building elements:",len(elements))
for element in elements:
  print("\n--------------------")
  print("Name:",element.Name)
  print("Type:",element.is_a())
  print("Global ID:",element.GlobalId)
  print("Description:",element.Description)

