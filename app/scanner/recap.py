servers = [
  {"name": "web-01", "status": "running", "type": "t3.micro"},
  {"name": "web-02", "status": "stopped", "type": "t3.micro"},
  {"name": "db-01", "status": "running"}
  ]

for s in servers:
    if s['status'] == 'stopped':
        print (f"Stopped server: {s['name']}")
    
import json
with open("myservers.json","w") as f:
    json.dump(servers,f,indent=4)
print("File written successfully")

with open("myservers.json","r") as f:
    data = json.load(f)
print(data) 