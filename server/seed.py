from app import app
from models import db, Hero, Power, HeroPower

with app.app_context():
    HeroPower.query.delete()
    Hero.query.delete()
    Power.query.delete()

    h1 = Hero(name="Kamala Khan", super_name="Ms. Marvel")
    h2 = Hero(name="Gwen Stacy", super_name="Spider-Gwen")

    p1 = Power(
        name="super strength",
        description="gives the wielder super-human strength beyond normal limits"
    )
    p2 = Power(
        name="flight",
        description="gives the wielder the ability to fly through the skies at high speed"
    )

    db.session.add_all([h1, h2, p1, p2])
    db.session.commit()

    hp1 = HeroPower(strength="Strong", hero_id=h1.id, power_id=p1.id)
    hp2 = HeroPower(strength="Average", hero_id=h2.id, power_id=p2.id)

    db.session.add_all([hp1, hp2])
    db.session.commit()
