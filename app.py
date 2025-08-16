from flask import Flask, request, render_template
from pytube import YouTube

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    video_url = request.form['video_url']
    
    try:
        yt = YouTube(video_url)
        title = yt.title
        return f"✅ Video fetched successfully: {title}"
    
    except Exception as e:
        return f"❌ Error: {str(e)}"

if __name__ == '__main__':
    app.run(debug=True)
