import csv
import json
from pathlib import Path

def json2csw(file_locatin, file_name, data_type):
    try:
        with open(file_locatin, "r") as file:
            extract = json.load(file)
    except FileExistsError:
        print("file already exists")
    except FileNotFoundError:
        print("file not found")

    final_file = [["alertId", "machineId", "firstActivity", f"{data_type}"]]

    for i in range(0,4):
        index = len(extract["alerts"][i]["entities"][f"{data_type}"])
        for x in range(index):
            alertid = extract["alerts"][i]["alertId"]
            machineId = extract["alerts"][i]["machineId"]
            firstActivity = extract["alerts"][i]["firstActivity"]
            data_instense = extract["alerts"][i]["entities"][f"{data_type}"][x]
            current_alert = []
            current_alert.extend([alertid,machineId,firstActivity,data_instense])
            final_file.append(current_alert)


    file_destination = Path.home() / "Desktop" / f"{file_name}.csv"
    try:
        with open(file_destination, "w") as file:
            writer = csv.writer(file,quotechar='"', quoting=csv.QUOTE_ALL)
            for row in final_file:
                writer.writerow(row)
    except FileExistsError:
        print("file already exists")
#where the json file is | what data you want extracted | the files desired name
json2csw("C:/Users/Tommy/PycharmProjects/madatory 1/incident.json","domains_dump", "domains")
json2csw("C:/Users/Tommy/PycharmProjects/madatory 1/incident.json","fileHashes_dump", "fileHashes")
json2csw("C:/Users/Tommy/PycharmProjects/madatory 1/incident.json","ips_dump", "ips")
json2csw("C:/Users/Tommy/PycharmProjects/madatory 1/incident.json","processes_dump", "processes")