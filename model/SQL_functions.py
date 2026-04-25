import other.banned_areas as bans
import sqlite3
from app import *

class output():
    _instance = None

    def __init__(self, DB_PATH):
        self.DB_PATH = DB_PATH

#######################################################################
# GET WHOLE TABLE
#######################################################################

    def get_whole_table(self,table_name):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "SELECT * FROM {0}".format(table_name)
        cur.execute(query)
        results = cur.fetchall()
        conn.close()
        return results

#######################################################################
# FIND FUNCTIONS
#######################################################################

    def find_admins(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Admins WHERE idAdmins = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
       
    def find_auth(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Auth WHERE idAuth = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_drone_sensor(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Drone_Sensor WHERE idDrone_Sensor = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_drones(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Drones WHERE idDrones = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_gps_position(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM GPS_position WHERE idGPS_position = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_messages(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Messages WHERE idMessages = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_missions(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Missions WHERE idMissions = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_sensor_info(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Sensor_info WHERE idSensor_info = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_sensors(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Sensors WHERE idSensors = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_shares(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Shares WHERE idShares = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_users(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Users WHERE idUsers = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_waypoints(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Waypoints WHERE idWaypoints = %s", (id,))
        entry = cur.fetchone()
        conn.close()
        return entry

#######################################################################
# EXTRA FINDS
#######################################################################
    
    def find_admin_w_user(self, idUser):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Admins WHERE Users_idUsers = %s", (idUser,))
        entry = cur.fetchone()
        conn.close()
        return entry
    
    def find_user_w_username(self, username):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Users WHERE Username = %s", (username,))
        entry = cur.fetchone()
        conn.close()
        return entry

    def find_user_w_username_n_pass(self, username, password):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Users WHERE Username = %s AND Password = %s", (username,password))
        entry = cur.fetchone()
        conn.close()
        return entry

    def find_drone_w_user(self, idUser):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Drones WHERE Users_idUsers = %s", (idUser,))
        entry = cur.fetchall()
        conn.close()
        return entry
    
    def find_share_w_user(self, idUser):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Shares WHERE Users_idUsers = %s", (idUser,))
        entry = cur.fetchall()
        conn.close()
        return entry
    
    def find_share_w_drone(self, idDrone):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Shares WHERE Drones_idDrones = %s", (idDrone,))
        entry = cur.fetchall()
        conn.close()
        return entry

    def find_missions_w_drone(self, idDrone):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Missions WHERE Drones_idDrones = %s", (idDrone,))
        entry = cur.fetchall()
        conn.close()
        return entry
    
    def find_waypoint_w_mission(self, idMission):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Waypoints WHERE Missions_idMissions = %s", (idMission,))
        entry = cur.fetchall()
        conn.close()
        return entry

    def find_drone_sens_w_drone(self, idDrone):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Drone_Sensor WHERE Drones_idDrones = %s", (idDrone,))
        entry = cur.fetchall()
        conn.close()
        return entry
    
    def find_drone_sens_w_sens(self, idSensor):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Drone_Sensor WHERE Sensors_idSensors = %s", (idSensor,))
        entry = cur.fetchall()
        conn.close()
        return entry

    def find_GPS_pos_w_drone(self, idDrone):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM GPS_position WHERE Drones_idDrones = %s", (idDrone,))
        entry = cur.fetchall()
        conn.close()
        return entry
    
    def find_messages_w_drone(self, idDrone):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Messages WHERE Drones_idDrones = %s", (idDrone,))
        entry = cur.fetchall()
        conn.close()
        return entry
    
    def find_sens_info_w_drone_sens(self, idDrone_sensor):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FORM Sensor_Info WHERE Drone_Sensor_idDrone_Sensor = %s", (idDrone_sensor,))
        entry = cur.fetchall()
        conn.close()
        return entry
    
#######################################################################
# MAPA BETETZEKO INFORMAZIOA
#######################################################################

    def get_banned_areas(self, droneType):
        if droneType.lower() == "plane":
            return(bans.planeBans)
        elif droneType.lower() == "helicopter":
            return(bans.planeBans)
    
    def get_restricted_areas(self, droneType):
        if droneType.lower() == "plane":
            return(bans.planeLimits)
        elif droneType.lower() == "helicopter":
            return(bans.planeLimits)
        

#######################################################################
#######################################################################
#######################################################################

class input():
    _instance = None

    def __init__(self, DB_PATH):
        self.DB_PATH = DB_PATH

#######################################################################
# INSERT FUNCTIONS
#######################################################################

    def insert_admins(self, idUser):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Admins (Users_idUsers) VALUES (%s)"
        cur.execute(query,(idUser,))
        conn.commit()
        conn.close()
    
    def insert_auth(self, id):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Auth (idAuth) VALUES (%s)"
        cur.execute(query,(id,))
        conn.commit()
        conn.close()
    
    def insert_drone_sensor(self, idDrone, idSensor, nickname, quantity):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Drone_Sensor (Drones_idDrones, Sensors_idSensors, Nickname, Quantity) VALUES (%s,%s,%s,%s)"
        cur.execute(query,(idDrone, idSensor, nickname, quantity))
        conn.commit()
        conn.close()
    
    def insert_drones(self, name, type, idUser, description):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Drones (Name, Type, Users_idUsers, Description) VALUES (%s,%s,%s,%s)"
        cur.execute(query,(name, type, idUser, description))
        conn.commit()
        conn.close()
    
    def insert_gps_position(self, idDrone, longitude, latitude, altitude, heading, roll, pitch, timestamp):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO GPS_position (Drones_idDrones, Longitude, Latitude, Altitude, Heading, Roll, Pitch, TimeStamp) VALUES (%s,%s,%s,%s,%s,%s,%s,%s)"
        cur.execute(query,(idDrone, longitude, latitude, altitude, heading, roll, pitch, timestamp))
        conn.commit()
        conn.close()
    
    def insert_messages(self, idDrone, content, timestamp):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Messages (Drones_idDrones, Content, TimeStamp) VALUES (%s,%s,%s)"
        cur.execute(query,(idDrone, content, timestamp))
        conn.commit()
        conn.close()
    
    def insert_missions(self, idDrone, name, start, end):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Missions (Drones_idDrones, Name, Start, End) VALUES (%s,%s,%s,%s)"
        cur.execute(query,(idDrone, name, start, end))
        conn.commit()
        conn.close()
    
    def insert_sensor_info(self, idDrone_Sensor, value, timestamp):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Sensor_Info (Drone_Sensor_idDrone_Sensor, Value, TimeStamp) VALUES (%s,%s,%s)"
        cur.execute(query,(idDrone_Sensor, value, timestamp))
        conn.commit()
        conn.close()
    
    def insert_sensors(self, name, type, description):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Sensors (Name, Type, Description) VALUES (%s,%s,%s)"
        cur.execute(query,(name, type, description))
        conn.commit()
        conn.close()
    
    def insert_shares(self, idUser, idAuth, idDrone):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Shares (Users_idUsers, Auth_idAuth, Droneak_idDroneak) VALUES (%s,%s,%s)"
        cur.execute(query,(idUser, idAuth, idDrone))
        conn.commit()
        conn.close()
    
    def insert_users(self, username, password, name, email):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Users (Username, Password, Name, Email) VALUES (%s,%s,%s,%s)"
        cur.execute(query,(username, password, name, email))
        conn.commit()
        conn.close()
    
    def insert_waypoints(self, idMission, longitude, latitude, altitude, radius, status):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "INSERT INTO Waypoints (Missions_idMissions, Longitude, Latitude, Altitude, Radius, Status) VALUES (%s,%s,%s,%s,%s,%s)"
        cur.execute(query,(idMission, longitude, latitude, altitude, radius, status))
        conn.commit()
        conn.close()

#######################################################################
# UPDATE FUNCTIONS
#######################################################################

    def update_users(self, id, username, password, name, email):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "UPDATE Users SET Username = %s, Password = %s, Name = %s, Email = %s WHERE idUsers = %s"
        cur.execute(query,(username, password, name, email, id))
        conn.commit()
        conn.close()
    
    def update_drones(self, id, name, type, idUser, description):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "UPDATE Drones SET Name = %s, Type = %s, Users_idUsers = %s, Description = %s WHERE idDrones = %s"
        cur.execute(query,(name, type, idUser, description, id))
        conn.commit()
        conn.close()

    def update_sensors(self, id, name, type, description):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "UPDATE Sensors SET Name = %s, Type = %s, Description = %s WHERE idSensors = %s"
        cur.execute(query,(name, type, description, id))
        conn.commit()
        conn.close()

    def update_drone_sensor(self, id, idDrone, idSensor, nickname, quantity):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "UPDATE Sensors SET Drones_idDrones = %s, Sensors_idSensors = %s, Nickname = %s, Quantity = %s WHERE idDrone_Sensor = %s"
        cur.execute(query,(idDrone, idSensor, nickname, quantity, id))
        conn.commit()
        conn.close()
    
    def update_waypoint(self, id, idMission, longitude, latitude, altitude, radius, status):
        conn = sqlite3(self.DB_PATH)
        cur = conn.cursor()
        query = "UPDATE Sensors SET Missions_idMissions = %s, Longitude = %s, Latitude = %s, Altitude = %s, Radius = %s, Status = %s  WHERE idDrone_Sensor = %s"
        cur.execute(query,(idMission, longitude, latitude, altitude, radius, status, id))
        conn.commit()
        conn.close()