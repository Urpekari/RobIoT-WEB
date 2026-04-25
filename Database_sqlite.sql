PRAGMA foreign_keys = ON;

-- -----------------------------
-- Users
-- -----------------------------
DROP TABLE IF EXISTS Users;

CREATE TABLE Users (
  idUsers INTEGER PRIMARY KEY,
  Username TEXT NOT NULL UNIQUE,
  Password TEXT NOT NULL,
  Name TEXT,
  Email TEXT
);

-- -----------------------------
-- Admins
-- -----------------------------
DROP TABLE IF EXISTS Admins;

CREATE TABLE Admins (
  idAdmins INTEGER PRIMARY KEY,
  Users_idUsers INTEGER NOT NULL,
  FOREIGN KEY (Users_idUsers) REFERENCES Users(idUsers)
);

CREATE INDEX idx_Admins_Users ON Admins(Users_idUsers);

-- -----------------------------
-- Auth
-- -----------------------------
DROP TABLE IF EXISTS Auth;

CREATE TABLE Auth (
  idAuth TEXT PRIMARY KEY
);

-- -----------------------------
-- Drones
-- -----------------------------
DROP TABLE IF EXISTS Drones;

CREATE TABLE Drones (
  idDrones INTEGER PRIMARY KEY,
  Name TEXT NOT NULL,
  Type TEXT NOT NULL,
  Users_idUsers INTEGER NOT NULL,
  Description TEXT,
  FOREIGN KEY (Users_idUsers) REFERENCES Users(idUsers)
);

CREATE INDEX idx_Drones_Users ON Drones(Users_idUsers);

-- -----------------------------
-- Shares
-- -----------------------------
DROP TABLE IF EXISTS Shares;

CREATE TABLE Shares (
  idShares INTEGER PRIMARY KEY,
  Users_idUsers INTEGER NOT NULL,
  Auth_idAuth TEXT NOT NULL,
  Drones_idDrones INTEGER NOT NULL,
  FOREIGN KEY (Users_idUsers) REFERENCES Users(idUsers),
  FOREIGN KEY (Auth_idAuth) REFERENCES Auth(idAuth),
  FOREIGN KEY (Drones_idDrones) REFERENCES Drones(idDrones)
);

CREATE INDEX idx_Shares_Users ON Shares(Users_idUsers);
CREATE INDEX idx_Shares_Auth ON Shares(Auth_idAuth);
CREATE INDEX idx_Shares_Drones ON Shares(Drones_idDrones);

-- -----------------------------
-- Messages
-- -----------------------------
DROP TABLE IF EXISTS Messages;

CREATE TABLE Messages (
  idMessages INTEGER PRIMARY KEY,
  Drones_idDrones INTEGER NOT NULL,
  Content TEXT,
  TimeStamp TEXT,
  FOREIGN KEY (Drones_idDrones) REFERENCES Drones(idDrones)
);

CREATE INDEX idx_Messages_Drones ON Messages(Drones_idDrones);

-- -----------------------------
-- GPS_position
-- -----------------------------
DROP TABLE IF EXISTS GPS_position;

CREATE TABLE GPS_position (
  idGPS_position INTEGER PRIMARY KEY,
  Drones_idDrones INTEGER NOT NULL,
  Longitude REAL,
  Latitude REAL,
  Altitude REAL,
  Heading REAL,
  Roll REAL,
  Pitch REAL,
  TimeStamp TEXT,
  FOREIGN KEY (Drones_idDrones) REFERENCES Drones(idDrones)
);

CREATE INDEX idx_GPS_Drones ON GPS_position(Drones_idDrones);

-- -----------------------------
-- Sensors
-- -----------------------------
DROP TABLE IF EXISTS Sensors;

CREATE TABLE Sensors (
  idSensors INTEGER PRIMARY KEY,
  Name TEXT NOT NULL,
  Type TEXT,
  Description TEXT
);

-- -----------------------------
-- Drone_Sensor
-- -----------------------------
DROP TABLE IF EXISTS Drone_Sensor;

CREATE TABLE Drone_Sensor (
  idDrone_Sensor INTEGER PRIMARY KEY,
  Drones_idDrones INTEGER NOT NULL,
  Sensors_idSensors INTEGER NOT NULL,
  Nickname TEXT,
  Quantity INTEGER NOT NULL,
  FOREIGN KEY (Drones_idDrones) REFERENCES Drones(idDrones),
  FOREIGN KEY (Sensors_idSensors) REFERENCES Sensors(idSensors)
);

CREATE INDEX idx_DroneSensor_Drones ON Drone_Sensor(Drones_idDrones);
CREATE INDEX idx_DroneSensor_Sensors ON Drone_Sensor(Sensors_idSensors);

-- -----------------------------
-- Sensor_Info
-- -----------------------------
DROP TABLE IF EXISTS Sensor_Info;

CREATE TABLE Sensor_Info (
  idSensor_Info INTEGER PRIMARY KEY,
  Drone_Sensor_idDrone_Sensor INTEGER NOT NULL,
  Value REAL,
  TimeStamp TEXT,
  FOREIGN KEY (Drone_Sensor_idDrone_Sensor) REFERENCES Drone_Sensor(idDrone_Sensor)
);

CREATE INDEX idx_SensorInfo_DroneSensor ON Sensor_Info(Drone_Sensor_idDrone_Sensor);

-- -----------------------------
-- Missions
-- -----------------------------
DROP TABLE IF EXISTS Missions;

CREATE TABLE Missions (
  idMissions INTEGER PRIMARY KEY,
  Drones_idDrones INTEGER NOT NULL,
  Name TEXT,
  Start TEXT,
  End TEXT,
  FOREIGN KEY (Drones_idDrones) REFERENCES Drones(idDrones)
);

CREATE INDEX idx_Missions_Drones ON Missions(Drones_idDrones);

-- -----------------------------
-- Waypoints
-- -----------------------------
DROP TABLE IF EXISTS Waypoints;

CREATE TABLE Waypoints (
  idWaypoints INTEGER PRIMARY KEY,
  Missions_idMissions INTEGER NOT NULL,
  Longitude REAL,
  Latitude REAL,
  Altitude REAL,
  Radius REAL,
  Status TEXT,
  FOREIGN KEY (Missions_idMissions) REFERENCES Missions(idMissions)
);

CREATE INDEX idx_Waypoints_Missions ON Waypoints(Missions_idMissions);

-- -----------------------------
-- Data (Auth)
-- -----------------------------
INSERT INTO Auth (idAuth) VALUES ('Admin');
INSERT INTO Auth (idAuth) VALUES ('Control');
INSERT INTO Auth (idAuth) VALUES ('See');