import os
import random
from flask import Flask, render_template

app = Flask(__name__)


def get_sides():
    """
    Devuelve el número de caras que debe tener el dado.
    Lee la variable de entorno 'DICE_SIDES'. Si no es válida o no existe,
    usa 6 por defecto.
    """
    default_sides = 6

    sides_str = os.getenv("DICE_SIDES")
    
    if sides_str is not None:
        try:
            sides = int(sides_str)
        
            if sides >= 2:
                return sides
            
        except ValueError:
    
            
            pass 
        
    return default_sides


@app.route("/")
def index():
    
    sides = get_sides()
    
    result = random.randint(1, sides)
    
    print(f"LANZAMIENTO: Dado de {sides} caras -> Resultado: {result}")
    
    return render_template("index.html", result=result, sides=sides)


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    
    app.run(host="0.0.0.0", port=5000)