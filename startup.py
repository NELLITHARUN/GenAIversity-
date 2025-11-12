import json
from fastapi import FastAPI, Request


app = FastAPI()

@app.get("/home_page")
def welcome_home():
    return {"message": "Welcome to the Home Page!"}


    

@app.get('/get_data/{_id}')
def get_data(_id):
    print('id ---',_id)
    with open("sample_db.json", "r") as file:
        data=json.load(file)
    for rec in data:
        if rec['_id']==int(_id):
            return {"recound found":rec}
    else:
        return {"message":"record not found"}


#wite a post api to add data to json file
@app.put('/insert_data/')
async def insert_data(request:Request):
    payload= await request.json()
    with open("sample_db.json", "r") as file:
        _data=json.load(file)
    for rec in _data:
        if rec['_id']==payload['_id']:
            return {"message":"record with this id already exists"}
    else:
        _data.append(payload)
        with open("sample_db.json", "w") as file:
            json.dump(_data, file, indent=2)
        return {"message":"record inserted successfully"}
    
 #write a delete api to delete data from json file based on _id   
@app.delete('/delete_data/{_id}')
def delete_data(_id):
    with open("sample_db.json", "r") as file:
        _data=json.load(file)
    for  rec in _data:
        if rec['_id']==int(_id):
            _data.remove(rec)
            with open("sample_db.json", "w") as file:
                json.dump(_data, file, indent=2)
            return {"message":"record deleted successfully"}
    else:
        return {"message":"record not found"}
    


#write a post api to update data in json file based on _id
@app.post('/update_data')
async def update_data(request:Request):
    payload= await request.json()
    with open("sample_db.json", "r") as file:
        _data=json.load(file)
    for  rec in _data:
        if rec['_id']==payload['_id']:
            rec.update(payload)
            with open("sample_db.json", "w") as file:
                json.dump(_data, file, indent=2)
            return {"message":"record updated successfully"}
    else:
        return {"message":"record not found"}
    

    
if __name__ == "__main__":
    app.run(host="localhost",port=8000, debug=True)