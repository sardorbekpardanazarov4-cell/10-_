def pet_gone(items, pet_name):
    pet = pet_name.capitalize()

    if pet_name in items:
        return f"{pet} is gone..."
    else:
        return f"{pet} is here!"
