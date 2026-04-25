import other.banned_areas as bans
from app import *
from multimethod import *

from model.SQL_functions import output, input

from model.gpspoint import gpspoint
from model.drone_osoa import drone_osoa

from model.admins import *
from model.auth import *
from model.drone_sensor import *
from model.drones import *
from model.gps_position import *
from model.messages import *
from model.missions import *
from model.sensor_info import *
from model.sensors import *
from model.shares import *
from model.users import *
from model.waypoints import *

# Klase bat badago datuak gordetzen dituena, klasea bidaltzea lehenetsiko dugu
# Adibidez, droneID edo erabiltzaile izena bidali nahi izatekotan, drone klaseko objektu bat eta erabiltzailea klaseko objektuak lehenetsiko ditugu

class database_controller():

    def __init__(self, DB_PATH):
        self.DB_PATH = DB_PATH
        self.dboutput = output(DB_PATH)
        self.dbinput = input(DB_PATH)

    #def create_dowload_file(self,...):

#######################################################################
# CREATE CSV FILE
#######################################################################

    def create_csv(self,name):
        csv_array=[]
        array=self.get_info(name)
        for row in array:
            for column in row:
                csv_array.append(str(column))
                csv_array.append(';')
            csv_array=csv_array[:-1]
            csv_array.append('\n')
        return csv_array

#######################################################################
# OBTAIN TABLES
#######################################################################

    def get_Admins_tb(self):
        
        raw_data = self.dboutput.get_whole_table("Admins")
        
        entry_list = []
        for entry in raw_data:
            admin = self.prepare_admin(entry)
            entry_list.append(admin)
        
        return entry_list
    
    def get_Auth_tb(self):

        raw_data = self.dboutput.get_whole_table("Auth")
        
        entry_list = []
        for entry in raw_data:
            auth = self.prepare_auth(entry)
            entry_list.append(auth)
        
        return entry_list
    

    
    def get_Drone_Sensor_tb(self):

        raw_data = self.dboutput.get_whole_table("Drone_Sensor")
        
        entry_list = []
        for entry in raw_data:
            drone_sensor = self.prepare_drone_sensor(entry)
            entry_list.append(drone_sensor)
        
        return entry_list

    def get_Drones_tb(self):

        raw_data = self.dboutput.get_whole_table("Drones")
        
        entry_list = []
        for entry in raw_data:
            drone = self.prepare_drone(entry)
            entry_list.append(drone)
        
        return entry_list
    
    def get_GPS_position_tb(self):

        raw_data = self.dboutput.get_whole_table("GPS_position")
        
        entry_list = []
        for entry in raw_data:
            gps_position = self.prepare_gps_position(entry)
            entry_list.append(gps_position)
        
        return entry_list

    def get_Messages_tb(self):

        raw_data = self.dboutput.get_whole_table("Messages")
        
        entry_list = []
        for entry in raw_data:
            message = self.prepare_message(entry)
            entry_list.append(message)
        
        return entry_list
        
    def get_Missions_tb(self):

        raw_data = self.dboutput.get_whole_table("Missions")
        
        entry_list = []
        for entry in raw_data:
            mission = self.prepare_mission(entry)
            entry_list.append(mission)
        
        return entry_list
    
    def get_Sensor_info_tb(self):

        raw_data = self.dboutput.get_whole_table("Sensor_info")
        
        entry_list = []
        for entry in raw_data:
            sensor_info = self.prepare_sensor_info(entry)
            entry_list.append(sensor_info)
        
        return entry_list

    def get_Sensors_tb(self):

        raw_data = self.dboutput.get_whole_table("Sensors")
        
        entry_list = []
        for entry in raw_data:
            sensor = self.prepare_sensor(entry)
            entry_list.append(sensor)
        
        return entry_list
        
    def get_Shares_tb(self):

        raw_data = self.dboutput.get_whole_table("Shares")
        
        entry_list = []
        for entry in raw_data:
            share = self.prepare_share(entry)
            entry_list.append(share)
        
        return entry_list
    
    def get_Users_tb(self):

        raw_data = self.dboutput.get_whole_table("Users")
        
        entry_list = []
        for entry in raw_data:
            user = self.prepare_user(entry)
            entry_list.append(user)
        
        return entry_list
    
    def get_Waypoints_tb(self):

        raw_data = self.dboutput.get_whole_table("Waypoints")
        
        entry_list = []
        for entry in raw_data:
            waypoint = self.prepare_waypoint(entry)
            entry_list.append(waypoint)
        
        return entry_list

#######################################################################
# PREPARE FUNCTIONS
#######################################################################
    
    def prepare_admin(self, entry):
        user = self.dboutput.find_users(entry[1])
        admin = Admins(entry, Users(user))
        return admin
    
    def prepare_drone_sensor(self, entry):
        drone = self.dboutput.find_drones(entry[1])
        user = self.dboutput.find_users(drone[3])
        sensor = self.dboutput.find_sensors(entry[2])
        drone_sensor = Drone_Sensor(entry, Drones(drone, Users(user)), Sensors(sensor))
        return drone_sensor
    
    def prepare_drone(self, entry):
        user = self.dboutput.find_users(entry[3])
        drone = Drones(entry, Users(user))
        return drone
    
    def prepare_gps_position(self, entry):
        drone = self.dboutput.find_drones(entry[1])
        user = self.dboutput.find_users(drone[3])
        gps_position = GPS_position(entry, Drones(drone, Users(user)))
        return gps_position
    
    def prepare_message(self, entry):
        drone = self.dboutput.find_drones(entry[1])
        user = self.dboutput.find_users(drone[3])
        message = Messages(entry, Drones(drone, Users(user)))
        return message
    
    def prepare_mission(self, entry):
        drone = self.dboutput.find_drones(entry[1])
        user = self.dboutput.find_users(drone[3])
        mission = Missions(entry, Drones(drone, Users(user)))
        return mission
    
    def prepare_sensor_info(self, entry):
        drone_sensor = self.dboutput.find_drone_sensor(entry[1])
        drone = self.dboutput.find_drones(drone_sensor[1])
        user = self.dboutput.find_users(drone[3])
        sensor = self.dboutput.find_sensors(drone_sensor[2])
        sensor_info = Sensor_info(entry, Drone_Sensor(drone_sensor, Drones(drone, Users(user)), Sensors(sensor)))
        return sensor_info
    
    def prepare_auth(self, entry):
        auth = Auth(entry)
        return auth
    
    def prepare_sensor(self, entry):
        sensor = Sensors(entry)
        return sensor
    
    def prepare_share(self, entry):
        user = self.dboutput.find_users(entry[1])
        drone = self.dboutput.find_drones(entry[3])
        owner = self.dboutput.find_users(drone[3])
        share = Shares(entry, Users(user), Auth(entry[2]), Drones(drone, Users(owner)))
        return share
    
    def prepare_user(self, entry):
        user = Users(entry)
        return user
    
    def prepare_waypoint(self, entry):
        mission = self.dboutput.find_missions(entry[1])
        drone = self.dboutput.find_drones(mission[1])
        user = self.dboutput.find_users(drone[3])
        waypoint = Waypoints(entry, Missions(mission, Drones(drone, Users(user))))
        return waypoint

#######################################################################
# FIND FUNCTIONS
#######################################################################

    @multimethod
    def obtain_users(self, id):
        user_raw = self.dboutput.find_users(id)
        user = self.prepare_user(user_raw)
        return user
    
    @multimethod
    def obtain_users(self, username):
        user_raw = self.dboutput.find_user_w_username(username)
        user = self.prepare_user(user_raw)
        return user
    
    def obtain_drone(self, id):
        drone_raw = self.dboutput.find_drones(id)
        drone = self.prepare_drone(drone_raw)
        return drone
    
    def obtain_sensor(self, id):
        sensor_raw = self.dboutput.find_sensors(id)
        sensor = self.prepare_sensor(sensor_raw)
        return sensor
    
    def obtain_user_drones(self, idUser):
        owned = self.dboutput.find_drone_w_user(idUser)
        drones = []
        for drone_own in owned:
            drone = self.prepare_drone(drone_own)
            drones.append(drone)

        shared = self.dboutput.find_share_w_user(idUser)
        for drone_share in shared:
            share = self.prepare_share(drone_share)
            drones.append(share.drone)
        
        return drones

    def obtain_drone_info(self, idDrone):
        drone_raw = self.dboutput.find_drones(idDrone)
        drone_info = self.prepare_drone(drone_raw)

        drone_shared = self.dboutput.find_share_w_drone(idDrone)
        users = []
        for share_raw in drone_shared:
            share = self.prepare_share(share_raw)
            users.append(share.user)

        drone_missions = self.dboutput.find_missions_w_drone(idDrone)
        missions = []
        for mission_raw in drone_missions:
            mission = self.prepare_mission(mission_raw)
            missions.append(mission)
        
        drone_sensors = self.dboutput.find_drone_sens_w_drone(idDrone)
        sensors = []
        for drone_sensor_raw in drone_sensors:
            drone_sensor = self.prepare_drone_sensor(drone_sensor_raw)
            sensors.append(drone_sensor.sensor)

        return drone_info, users, missions, sensors

    def obtain_drone_GPS_info(self, idDrone):
        GPS_positions = self.dboutput.find_GPS_pos_w_drone(idDrone)
        GPS_info = []
        for pos in GPS_positions:
            gps_position = self.prepare_gps_position(pos)
            GPS_info.append(gps_position)
        
        return GPS_info
    
    def obtain_drone_missions(self, idDrone):
        drone_missions = self.dboutput.find_missions_w_drone(idDrone)
        missions = []
        for mission_raw in drone_missions:
            mission = self.prepare_mission(mission_raw)
            missions.append(mission)

        return missions

    def obtain_mission_waypoints(self, idMission):
        mission_waypoints = self.dboutput.find_waypoint_w_mission(idMission)
        waypoints = []
        for waypoint_raw in mission_waypoints:
            waypoint = self.prepare_waypoint(waypoint_raw)
            waypoints.append(waypoint)
        
        return waypoints
    
    '''def lortu_drone_GPS_informazioa(self, drone_id):
        gps_list_raw = self.dboutput.find_GPS_kokapen_w_drone(drone_id)
        gps_list = []
        for gps in gps_list_raw:
            gps_list.append(gpspoint(gps))

        return gps_list
    
    def lortu_hurrengo_jauzia(self, drone_id):
        gps_list_raw = self.dboutput.find_GPS_kokapen_w_drone(drone_id)
        hurr_jauz = None
        for gps in gps_list_raw:
            if gps[7] == "UPF":
                hurr_jauz = gpspoint(gps)
                break
        
        return hurr_jauz'''

    def lortu_azalerak (self, droneType):
        banned = self.dboutput.get_banned_areas(droneType)
        resticted = self.dboutput.get_restricted_areas(droneType)
        return banned, resticted


#######################################################################
# CHECK USER
#######################################################################

    def user_check(self, username, password):
        user_raw = self.dboutput.find_user_w_username_n_pass(username, password)
        if user_raw:
            user = self.prepare_user(user_raw)
            return user, True
        else:
            return None,False

#######################################################################
# INSERT FUNCTIONS
#######################################################################

    def insert_new_admin(self, idUser):
        self.dbinput.insert_admins(idUser)
    
    def insert_new_auth(self, auth):
        self.dbinput.insert_auth(auth)

    def insert_new_drone_sensor(self, idDrone, idSensor, nickname, quantity):
        self.dbinput.insert_drone_sensor(idDrone, idSensor, nickname, quantity)

    def insert_new_drone(self, name, type, idUser, description):
        self.dbinput.insert_drones(name, type, idUser, description)

    def insert_new_gps_position(self, idDrone, longitude, latitude, altitude, heading, roll, pitch, timestamp):
        self.dbinput.insert_gps_position(idDrone, longitude, latitude, altitude, heading, roll, pitch, timestamp)

    def insert_new_message(self, idDrone, content, timestamp):
        self.dbinput.insert_messages(idDrone, content, timestamp)
    
    def insert_new_mission(self, idDrone, name, start, end):
        self.dbinput.insert_missions(idDrone, name, start, end)

    def insert_new_sensor_info(self, idDrone_Sensor, value, timestamp):
        self.dbinput.insert_sensor_info(idDrone_Sensor, value, timestamp)

    def insert_new_sensor(self, name, type, description):
        self.dbinput.insert_sensors(name, type, description)

    @multimethod
    def insert_new_share(self, idUser, idAuth, idDrone):
        self.dbinput.insert_shares(idUser, idAuth, idDrone)

    @multimethod
    def insert_new_share(self, username, idAuth, idDrone):
        user = self.dboutput.find_user_w_username(username)
        self.dbinput.insert_shares(user[0], idAuth, idDrone)

    def insert_new_user(self, username, password, name, email):
        self.dbinput.insert_users(username, password, name, email)

    def insert_new_waypoint(self, idMission, longitude, latitude, altitude, radius, status):
        self.dbinput.insert_waypoints(idMission, longitude, latitude, altitude, radius, status)
    

    
    def sartu_ibilbide_berria(self, id_drone, koord_list, alt, head, timestmp):
        for koord in koord_list:
            self.dbinput.insert_GPS_kokapena(id_drone, koord[1], koord[0], alt, head, timestmp, "UPF")

    def eguneratu_heldutako_waypoint(self, gps_id):
        self.dbinput.update_GPS_kokapena(gps_id)
    
    def dronea_partekatu(self, drone_id, erab_name, baimen):
        erab = self.dboutput.find_erab_w_name(erab_name)
        if erab:
            self.dbinput.insert_Partekatzeak(erab[0],drone_id,baimen)
            return True
        
        else:
            return False
    
    def sentsoreak_esleitu(self, drone_id, sents_list):
        for sents in sents_list:
            self.dbinput.insert_Drone_Sentsore("", drone_id, int(sents))
    
    def aldatu_dronea(self, izena, mota, deskribapena, drone_id):
        self.dbinput.update_Droneak(izena, mota, deskribapena, drone_id)