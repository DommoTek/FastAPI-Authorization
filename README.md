# What is this?
A rather rudimentary implementation of an API authorization check that validates the data provided in a POST request against that contained in the Server's Database, Returning a rather simple `401:Unauthorized` or Access/Session/etc Token for use by the requester.

My intention with this little project was to learn FastAPI and how it works with SQLite, as well as gain more hands-on experience with HTTP and the surrounding infrastructure.

### The correct data for a valid request is:
`UUID: ABCD1234  HWID: X9Y8Z7`

CURL post request for Windows:

`curl -X POST http://127.0.0.1:8000/auth -H "accept: application/json" -H "Content-Type: application/json" -d "{\"uuid\": \"ABCD1234\", \"hwid\": \"X9Y8Z7\"}"`

CURL post request for Linux:

`curl -X POST http://127.0.0.1:8000/auth -H "accept: application/json" -H "Content-Type: application/json" -d '{"uuid": "ABCD1234", "hwid": "X9Y8Z7"}'`


*These are from memory, please refer to the FastAPI Swagger UI Docs for the exact CURL string*

# Visual Logic Flow
![logic chart](https://res.cloudinary.com/dptonkgif/image/upload/v1772599254/FastAPI_Authentication_Flow-2026-03-04-044041_gvbszd.png)
