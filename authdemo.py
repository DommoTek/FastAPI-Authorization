import sqlite3
from uuid import uuid4
from pydantic import BaseModel
from fastapi import FastAPI, HTTPException, status

app = FastAPI()

class auth_package(BaseModel): # Declaring our expected format
    uuid: str 
    hwid: str


@app.post('/auth') # Create the Post Endpoint
def authenticate(to_auth: auth_package):
    with sqlite3.connect('C:\\PATH\\TO\\FILE\\demo_db.db') as conn: # Initializing the DB w/ WITH for auto cleanup
        cur = conn.cursor()
        # This SQL query retrieves the data from db matching auth_package data, it can be viewed as a pseudo-authentication step 
        cur.execute('SELECT uuid, hwid FROM users WHERE uuid = ? AND hwid = ?', [to_auth.uuid, to_auth.hwid])
        row = cur.fetchone()
        if row != None: # Ensuring the returned data is as expected to avoid errors
            uuid_db, hwid_db = row[0], row[1] # since row returns a tuple, we can directly assign the values to verbose vars for readability
            if to_auth.uuid == uuid_db and to_auth.hwid == hwid_db: # The actual "authentication", return random token if uuid/hwids are as expected
                return uuid4()
        raise HTTPException(status_code=401) # If they aren't as expected, return a 401:Unauthorized to User
