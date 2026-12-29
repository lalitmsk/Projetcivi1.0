import ifcopenshell
import pandas as pd
model=ifcopenshell.open(r"C:\Users\ASUS TUF\OneDrive\Documents\project 2.ifc")
categories=[
  "IfcWall","IfcSlab","IfcColumn","IfcBeam","IfcDoor","IfcWindow"
]
data=[]
for category in categories:
  elements=model.by_type(category)
  for element in elements:
    data.append({
      "Global_ID":element.GlobalId,
      "Name":element.Name,
      "Category":element.is_a(),
      "Description":element.Description
    })
df=pd.DataFrame(data)
df.to_csv("exports/building_elements.csv",index=False)
print("Extraction completed!")
print("Total elements:",len(df))
print(df.head())

