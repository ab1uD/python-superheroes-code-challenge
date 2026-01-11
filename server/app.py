from flask import Flask, request, jsonify
from flask_migrate import Migrate
from models import db, Hero, Power, HeroPower

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///app.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate = Migrate(app, db)


@app.get("/heroes")
def get_heroes():
    heroes = Hero.query.all()
    return jsonify([hero.to_dict() for hero in heroes]), 200


@app.get("/heroes/<int:id>")
def get_hero(id):
    hero = Hero.query.get(id)
    if not hero:
        return {"error": "Hero not found"}, 404

    return {
        "id": hero.id,
        "name": hero.name,
        "super_name": hero.super_name,
        "hero_powers": [
            {
                "id": hp.id,
                "hero_id": hp.hero_id,
                "power_id": hp.power_id,
                "strength": hp.strength,
                "power": hp.power.to_dict()
            }
            for hp in hero.hero_powers
        ]
    }, 200


@app.get("/powers")
def get_powers():
    powers = Power.query.all()
    return jsonify([power.to_dict() for power in powers]), 200


@app.get("/powers/<int:id>")
def get_power(id):
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404
    return power.to_dict(), 200


@app.patch("/powers/<int:id>")
def update_power(id):
    power = Power.query.get(id)
    if not power:
        return {"error": "Power not found"}, 404

    try:
        power.description = request.json.get("description")
        db.session.commit()
        return power.to_dict(), 200
    except Exception:
        db.session.rollback()
        return {"errors": ["validation errors"]}, 400


@app.post("/hero_powers")
def create_hero_power():
    try:
        hero_power = HeroPower(
            strength=request.json["strength"],
            hero_id=request.json["hero_id"],
            power_id=request.json["power_id"]
        )
        db.session.add(hero_power)
        db.session.commit()

        return {
            "id": hero_power.id,
            "hero_id": hero_power.hero_id,
            "power_id": hero_power.power_id,
            "strength": hero_power.strength,
            "hero": hero_power.hero.to_dict(),
            "power": hero_power.power.to_dict()
        }, 201

    except Exception:
        db.session.rollback()
        return {"errors": ["validation errors"]}, 400
