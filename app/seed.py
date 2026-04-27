from app.database import SessionLocal, engine, Base
from app.models import Character, Actor

Base.metadata.create_all(bind=engine)


def seed_data():
    db = SessionLocal()

    # reset tables
    db.query(Character).delete()
    db.query(Actor).delete()

    # --------------- ACTORS / VOICE CAST ---------------
    actors = [
        Actor(
            name="Ashly Burch",
            nationality="American",
            bio="Voice of Tiny Tina and other characters in the Borderlands series.",
        ),
        Actor(
            name="Mikaela Hoover",
            nationality="American",
            bio="Voice actress credited for new Vault Hunter roles in later Borderlands entries.",
        ),
        Actor(
            name="Chris Hardwick",
            nationality="American",
            bio="Voice of Vaughn, the self‑proclaimed bandit king.",
        ),
        Actor(
            name="Ray Chase",
            nationality="American",
            bio="Frequently voices antagonists and charismatic villains in games and anime.",
        ),
        Actor(
            name="Claudia Black",
            nationality="Australian",
            bio="Voice of Tannis and other brilliant, eccentric scientists.",
        ),
        Actor(
            name="Damian Clarke",
            nationality="Australian",
            bio="Known in the series as the voice of Handsome Jack.",
        ),
        Actor(
            name="Colleen Clinkenbeard",
            nationality="American",
            bio="Voice actress who often portrays tough, sarcastic leaders.",
        ),
    ]

    db.add_all(actors)
    db.commit()

    # --------------- BORDERLANDS 4 CHARACTERS ---------------
    characters = [
        Character(
            name="Tiny Tina",
            description="Explosives expert with a love for chaos and Bunkers & Badasses.",
            actor_id=1,
            game="Borderlands 4",
            affiliation="Crimson Raiders",
        ),
        Character(
            name="Nova",
            description="New Vault Hunter siren who manipulates hard‑light constructs.",
            actor_id=2,
            game="Borderlands 4",
            affiliation="Vault Hunter",
        ),
        Character(
            name="Vaughn",
            description="Former Hyperion pencil‑pusher turned bandit king of Pandora.",
            actor_id=3,
            game="Borderlands 4",
            affiliation="Crimson Raiders",
        ),
        Character(
            name="Overlord Helios",
            description="Charismatic AI antagonist born from a fragment of Handsome Jack.",
            actor_id=4,
            game="Borderlands 4",
            affiliation="Main Antagonist",
        ),
        Character(
            name="Patricia Tannis",
            description="Brilliant, unhinged scientist obsessed with Eridian technology.",
            actor_id=5,
            game="Borderlands 4",
            affiliation="Crimson Raiders",
        ),
        Character(
            name="Jack’s Echo",
            description="Residual construct carrying the snark and ego of Handsome Jack.",
            actor_id=6,
            game="Borderlands 4",
            affiliation="Antagonist",
        ),
        Character(
            name="Commander Steele II",
            description="No‑nonsense leader rebuilding the Crimson Lance with her own agenda.",
            actor_id=7,
            game="Borderlands 4",
            affiliation="Crimson Lance",
        ),
    ]

    db.add_all(characters)
    db.commit()
    db.close()