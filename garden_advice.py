"""Garden advice app.

Gives gardening tips based on the season and the type of plant.
"""

# Advice is stored in dictionaries, so new seasons and plants can be
# added in one place without writing more if/elif statements.
SEASON_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
    "spring": "Prepare your soil and start planting new seedlings.",
    "autumn": "Clear fallen leaves and plant spring-flowering bulbs.",
}

PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
    "herb": "Pick leaves often to keep the plant bushy.",
    "succulent": "Water sparingly and give it plenty of sun.",
}


def get_season_advice(season):
    """Return the advice for a season, or a default message."""
    return SEASON_ADVICE.get(season, "No advice for this season.")


def get_plant_advice(plant_type):
    """Return the advice for a type of plant, or a default message."""
    return PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")


def build_advice(season, plant_type):
    """Combine the season and plant advice into one message."""
    return get_season_advice(season) + "\n" + get_plant_advice(plant_type)


def main():
    # Hardcoded values for the season and plant type.
    # TODO: Replace with input() to allow user interaction.
    season = "summer"
    plant_type = "flower"

    print(build_advice(season, plant_type))


if __name__ == "__main__":
    main()
