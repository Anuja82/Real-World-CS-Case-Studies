services={
    "Web Server":True,
    "Database":True,
    "Email Service":False
}
def check_health(service_name,status):
    if status:
        print(service_name,":HEALTHY")
    else:
        print(service_name,":UNHEALTHY")
print("SERVICE HEALTH REPORT")
print("---------------------")
for service, status in services.items():
    check_health(service, status)