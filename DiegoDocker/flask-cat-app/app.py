from flask import Flask, render_template
import random

app = Flask(__name__)

# list of cat images
images = [
    "https://blog.vicensvives.com/wp-content/uploads/2019/02/GATO2.gif",
    "https://i.pinimg.com/originals/9c/2b/17/9c2b1728c363e5f10fbdfca69a517f2b.gif",
    "https://img2.huffingtonpost.es/uploads/2022/12/07/6390d93f25f77.gif",
    "https://i.pinimg.com/originals/ea/8b/13/ea8b137fbc46bea2f12cc9087e57053d.gif",
    "https://blog.vicensvives.com/wp-content/uploads/2019/02/GATO10.gif",
    "https://media.tenor.com/0Q5IZ6e9pC8AAAAM/cat-cute-cat.gif"
   
    ]

@app.route('/')
def index():
    url = random.choice(images)
    return render_template('index.html', url=url)

if __name__ == "__main__":
    app.run(host="0.0.0.0")