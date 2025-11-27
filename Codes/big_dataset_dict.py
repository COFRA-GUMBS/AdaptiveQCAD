datasets = {
    "Concrete": {
        "MyColList": ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "Age", "Strength"],
        "MyContextList": ["C1", "C2", "C3", "C4", "C5", "C6", "C7", "Age"],
        "MyBehaveList": ["Strength"],
        "dataset_value": 1030,
    "anomaly_value": 50,
    "neighbour_value": 500
    },
    "ElNino": {
        "MyColList": ["Observation", "Year", "Month", "Day", "Zonal_Winds", "Meridional_Winds", "Humidity", "Air_Temp", "Sea_Surface_Temp", "Latitude", "Longitude"],
        "MyContextList": ["Observation", "Year", "Month", "Day", "Latitude", "Longitude"],
        "MyBehaveList": ["Zonal_Winds", "Meridional_Winds", "Humidity", "Air_Temp", "Sea_Surface_Temp"],    
        "dataset_value": 20000,
    "anomaly_value": 200,
    "neighbour_value": 500
    },
    "gasEmission": {
        "MyColList": ["AT", "AP", "AH", "AFDP", "GTEP", "TIT", "TAT", "CDP", "TEY", "CO", "NOX"],
        "MyContextList": ["AT", "AP", "AH", "AFDP", "GTEP", "TIT", "TAT", "CDP"],
        "MyBehaveList": ["TEY", "CO", "NOX"],    
        "dataset_value": 7384,
    "anomaly_value": 100,
    "neighbour_value": 500
    },
    "Maintenance": {
        "MyColList": ["LeverPosition", "ShipSpeed", "GTT", "GTn", "GGn", "Ts", "Tp", "T48", "T1", "T2", "P48", "P1", "P2", "Pexh", "TIC", "mf", "CompressorDecay", "TurbineDecay"],
        "MyContextList": ["LeverPosition", "GTT", "GTn", "GGn", "Ts", "Tp", "T48", "T1", "T2", "P48", "P1", "P2", "Pexh", "TIC", "mf"],
        "MyBehaveList": ["ShipSpeed", "CompressorDecay", "TurbineDecay"],    
    "dataset_value": 11934,
    "anomaly_value": 100,
    "neighbour_value": 500
    },
    "parkinson": {
    "MyColList": [
        "subject", "age", "sex", "test_time", "motor_UPDRS", "total_UPDRS",
        "Jitter", "Jitter_Abs", "Jitter_RAP", "Jitter_PPQ5", "Jitter_DDP",
        "Shimmer", "Shimmer_dB", "Shimmer_APQ3", "Shimmer_APQ5", 
        "Shimmer_APQ11", "Shimmer_DDA", "NHR", "HNR", "RPDE", "DFA", "PPE"
    ],
    "MyContextList": [
        "subject", "age", "sex", "test_time", "Jitter", "Jitter_Abs", "Jitter_RAP", 
        "Jitter_PPQ5", "Jitter_DDP", "Shimmer", "Shimmer_dB", "Shimmer_APQ3", 
        "Shimmer_APQ5", "Shimmer_APQ11", "Shimmer_DDA", "NHR", "HNR", 
        "RPDE", "DFA", "PPE"
    ],
    "MyBehaveList": ["motor_UPDRS", "total_UPDRS"],    
    "dataset_value": 5875,
    "anomaly_value": 100,
    "neighbour_value": 500
    },
    "abalone": {
        "MyColList": ["Sex", "Length", "Diameter", "Height", "Whole weight", "Shucked weight", "Viscera weight", "Shell weight", "Rings"],
        "MyContextList": ["Sex", "Length", "Diameter", "Height"],
        "MyBehaveList": ["Whole weight", "Shucked weight", "Viscera weight", "Shell weight", "Rings"],
        "dataset_value": 4177,
        "anomaly_value": 100,
        "neighbour_value": 500
    },
    "AirFoil": {
        "MyColList": ["f", "alpha", "c", "U_infinity", "delta", "SSPL"],
        "MyContextList": ["f", "alpha", "c", "U_infinity", "delta"],
        "MyBehaveList": ["SSPL"],
    "dataset_value": 1503,
    "anomaly_value": 70,
    "neighbour_value": 500
    },
    "FishWeight" : {
        "MyColList":  ['Species', 'Length1', 'Length2', 'Length3', 'Height', 'Width','Weight'],
        "MyContextList": ['Species', 'Length1', 'Length2', 'Length3', 'Height', 'Width'],
        "MyBehaveList" : ["Weight"],
        "dataset_value": 159,
        "anomaly_value":15,
        "neighbour_value":79 
    },
    "forestFires" : {
        "MyColList":  ['X', 'Y', 'month', 'day','FFMC', 'DMC', 'DC', 'ISI', 'temp', 'RH', 'wind', 'rain', 'area'],
        "MyContextList": ['X', 'Y', 'month', 'day'],
        "MyBehaveList" : ['FFMC', 'DMC', 'DC', 'ISI', 'temp', 'RH', 'wind', 'rain', 'area'],
        "dataset_value": 517,
        "anomaly_value":50,
        "neighbour_value":258 
    },
    "hepatitis" : {
        "MyColList":  ['Sex', 'Age', 'Category','ALB', 'ALP', 'ALT', 'AST', 'BIL', 'CHE', 'CHOL', 'CREA', 'GGT', 'PROT'],
        "MyContextList": ['Sex', 'Age', 'Category'],
        "MyBehaveList" : ['ALB', 'ALP', 'ALT', 'AST', 'BIL', 'CHE', 'CHOL', 'CREA', 'GGT', 'PROT'],
        "dataset_value": 615,
        "anomaly_value":30,
        "neighbour_value":307 
    },
    "QSUniversityRanking" : {
        "MyColList":  ['World2018', 'National2018', 'World2019', 'National2019','World2020', 'National2020', 'Country','Academic Reputation', 'Employer Reputation', 'Faculty Student','Citations per Faculty', 'International Faculty', 'International Students'],
        "MyContextList": ['World2018', 'National2018', 'World2019', 'National2019','World2020', 'National2020', 'Country'],
        "MyBehaveList" : ['Academic Reputation', 'Employer Reputation', 'Faculty Student','Citations per Faculty', 'International Faculty', 'International Students'],
        "dataset_value": 475,
        "anomaly_value":40,
        "neighbour_value":237 
    },

    "EnergyEfficiency" : {
        "MyColList":  ["X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8","Y1", "Y2"],
        "MyContextList": ["X1", "X2", "X3", "X4", "X5", "X6", "X7", "X8"],
        "MyBehaveList" : ["Y1", "Y2"],
        "dataset_value": 768,
        "anomaly_value":50,
        "neighbour_value":384 
    },
    "BostonHousePrice" : {
        "MyColList":  ["CRIM", "ZN", "INDUS", "CHAS", "NOX", "RM", "AGE", "DIS", "RAD", "TAX", "PTRATIO", "B","LSTAT","MEDV"],
        "MyContextList": ["CRIM", "ZN", "INDUS", "CHAS", "NOX", "RM", "AGE", "DIS", "RAD", "TAX", "PTRATIO", "B","LSTAT"],
        "MyBehaveList" : ["MEDV"],
        "dataset_value": 506,
        "anomaly_value":40,
        "neighbour_value":253 
    },
        "heartFailure" : {
        "MyColList":  ["age", "sex", "smoking", "diabetes", "high_blood_pressure", "anaemia","ejection_fraction", "platelets", "serum_creatinine", "serum_sodium", "creatinine_phosphokinase", "time"],
        "MyContextList": ["age", "sex", "smoking", "diabetes", "high_blood_pressure", "anaemia"],
        "MyBehaveList" : ["ejection_fraction", "platelets", "serum_creatinine", "serum_sodium", "creatinine_phosphokinase", "time"],
        "dataset_value": 299,
        "anomaly_value":30,
        "neighbour_value":149 
    },
        "bodyfat" : {
        "MyColList":  ['Density', 'BodyFat', 'Age','Weight','Height','Neck','Chest','Abdomen','Hip','Thigh','Knee','Ankle','Biceps','Forearm'],
        "MyContextList": ['Age','Weight','Height','Neck','Chest','Abdomen','Hip','Thigh','Knee','Ankle','Biceps','Forearm'],
        "MyBehaveList" : ['Density', 'BodyFat'],
        "dataset_value": 252,
        "anomaly_value":15,
        "neighbour_value":126 
    }
}
