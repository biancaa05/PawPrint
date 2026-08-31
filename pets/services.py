def calculate_match_percentage(user_profile, pet):
    
    user_traits = set(user_profile.preferences.all())
    pet_traits = set(pet.traits.all())
    
    if len(user_traits) == 0:
        return 100
    
    common_traits = user_traits.intersection(pet_traits)
    match_score = (len(common_traits) / len(user_traits)) * 100

    return round(match_score)