from fastapi import FastAPI
import time
from datetime import datetime

app = FastAPI()    
#it is creating one web application , FastAPI is a class , 
# FastAPI() is an object called instance
 # make a fast api app and call it app 

SERVER_NAME = "server_1" 
# assigned a server name this is server 1 

@app.get("/")   
 # @ is a decorator it is a special tool in python 
# get is a method it request data 
#  "/" url path "/" is for homepage 
# @app.get("/") it does not call function immidiately it just registers the request 
def home():  # creating a fxn home 
    return {"message": f"Hello from {SERVER_NAME}"}

@app.get("/work")
def work(delay: int = 1): # if user give nothing default value for delay is one second 
    time.sleep(delay)  # this will pause browser delay seconds for eg ( time.sleep(5)  wait 5 sec )
    return {
        "server": SERVER_NAME,
        "delay": delay,
        "status": "completed"
    }

@app.get("/info")
# this will tell us from which server actually request is coming 
def info():
    return {
        "server": SERVER_NAME,
        "time": str(datetime.now()) # datetime.now() will tell exact date and time when request happens
                                    # for eg "time": "2026-05-02 17:28:16.037677"
    }