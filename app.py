import cloudinary
import cloudinary.uploader

from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os


cloudinary.config(
   CLOUD_NAME=your_cloud_name
API_KEY=your_api_key
API_SECRET=your_api_secret
)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'pdf'}



def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

app = Flask(__name__)

UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Make sure upload folder exists
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def home():
    files = []
    if os.path.exists("files.txt"):
        with open("files.txt", "r") as f:
            files = f.read().splitlines()
    return render_template('index.html', files=files)

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files['file']

    if file.filename == '':
        return redirect(url_for('home'))

    if file and allowed_file(file.filename):
        result = cloudinary.uploader.upload(file)
        url = result['secure_url']

        # save URL
        with open("files.txt", "a") as f:
            f.write(url + "\n")

    return redirect(url_for('home'))

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

@app.route('/delete/<filename>')
def delete_file(filename):
    os.remove(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    return redirect(url_for('home'))

if __name__ == "__main__":
    app.run(debug=True)