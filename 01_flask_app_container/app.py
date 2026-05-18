from flask import Flask, jsonify
app=Flask(__name__)

#Home route
@app.route("/")
def home():
    return jsonify({
        "message":"Flask Docker App Running"
    })
#Hello route
@app.route("/hello")
def hello():
    return jsonify({
        "message":"Hello from flask API"
    })
#Users route
@app.route("/users")
def users():
    users_list=[
    
        {"id":1,"name":"Aayush"},
        {"id":2,"name":"Rahul"},
        {"id":3,"name":"Aniket"}
    ]
    return jsonify(users_list)
if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)