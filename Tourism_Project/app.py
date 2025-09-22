from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# Load dataset
spots_df = pd.read_csv("data/chennai_tourist_spots.csv")

@app.route("/")
def home():
    # Get unique categories for homepage cards
    categories = spots_df["category"].unique()
    return render_template("index.html", categories=categories)

@app.route("/map")
def map_view():
    # Get category from query string
    category = request.args.get("category", None)
    if category:
        filtered = spots_df[spots_df["category"] == category]
    else:
        filtered = spots_df
    return render_template(
        "map.html",
        spots=filtered.to_dict(orient="records"),
        category=category
    )

if __name__ == "__main__":
    app.run(debug=True)
