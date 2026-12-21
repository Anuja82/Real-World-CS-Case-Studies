import logging
logging.basicConfig(filename="application.log",level=logging.DEBUG,format="%(asctime)s - %(levelname)s -%(message)s")
logging.info("Application started")
logging.debug("Checking user login")
username="Anuja"
password="1234"
if username=="Anuja" and password=="1234":
    logging.info("User login successful")
else:
    logging.warning("Invalid login attempt")
try:
    result=10/10
except ZeroDivisionError:
    logging.error("Division by zero error occurred")
logging.critical("Application monitoring completed")
print("Application executed successfully!")
print("Check application.log for recorded events.")
