from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
import os

app=Flask(__name__)

UPLOADED_FILE='static/uploads'
app.config['UPLOADED_FILE']=UPLOADED_FILE
@app.route("/",methods=["GET","POST"])

def home():
    profile=None

    if request.method=="POST":
        name=request.form["name"]
        bio=request.form["bio"]
        image=request.files["image"]

        image_name=secure_filename(image.filename)
        image_path=os.path.join(
            app.config['UPLOADED_FILE'],
            image_name
        )
        image.save(image_path)
        profile={
            "name":name,
            "bio":bio,
            "image":image_path
        }
    return render_template("index.html",profile=profile)
if (__name__ == "__main__"):
    app.run(debug=True)