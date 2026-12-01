from flask import Flask 
import os 

def home(): 
    return 'Hello from SDP!' 
if _name_ == '_main_': 
    app.run(host='0.0.0.0', port=int(os.getenv('PORT', 5000)))

app = Flask(_name_) 
@app.route('/') 
