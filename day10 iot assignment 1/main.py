from sensordata import sensordata
from database import execute_select_query
query="select *from soil_moiture"
logs=execute_select_query(query)
print(f"soil data: ",logs)

s2=sensordata()
while True:
    print(f"soil moiture management......")
    print("1.create record")
    print("2.read record")
    print("3.update record")
    print("4.delete record")
    print(f"5.check threshold")
    print("6.exit")

    choice=int(input("enter your choice :"))
    if choice==1:
        s2.add_record()
    elif choice==2:
         s2.display_record()
    elif choice==3:
         s2.update_record()
    elif choice==4:
         s2.delete_record()
    elif choice==5:
         s2.check_threshold()
         s2.display_record()
    elif choice==6:     
         print(f"thank you...!!")
         break
    else:
         print(f"invalid choice..")     

