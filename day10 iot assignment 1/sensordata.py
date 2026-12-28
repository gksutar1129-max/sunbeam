from database import execute_query
from database import execute_select_query
class sensordata :
    def __init__(self,sensor_id=0,moiture_level= 0.0):
        self.__sensor_id=sensor_id
        self.__level=moiture_level

    def accept_sensordata (self):
        self.__sensor_id=int(input("enter the id : "))
        self.__moiture_level=float(input("enter the moiture level : "))


    def display_record (self):
        print(self.__sensor_id,self.__moiture_level)

    def add_record(self):
        self.accept_sensordata()  
        query=f"insert into soil_moiture (sensor_id,moiture_level)values(\
            {self.__sensor_id},\
        {self.__moiture_level});"
        execute_query(query)

    def update_record(self):
        sensot_id=int(input("enter the update id: "))
        moiture_level=float(input("enter the moiture_level :"))
       # self.accept_sensordata() 
        query=f"update soil_moiture set moiture_level= '{moiture_level}' where sensor_id='{sensot_id}';"
        execute_query(query)    

    def delete_record(self):
            sensot_id=int(input("enter the delete id: "))
           
            #self.accept_sensordata() 
            query=f"delete from soil_moiture  where sensor_id='{sensot_id}';"
            execute_query(query)  
            print(f"deleted successfully ...")   

            
    def check_threshold(self):
        self.__moiture_level= float(input("enter the threshold  moiture_level :"))
        query= f"select *from soil_moiture where moiture_level <{self.__moiture_level};" 
        data= execute_select_query(query)
        print(f"record below threshold level: ")
        for i in data:
             print(i)
            
       

    
    
