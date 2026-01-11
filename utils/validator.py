import phonenumbers

def validate_number(number):
    try:
        parsed = phonenumbers.parse(number)
        return phonenumbers.is_possible_number(parsed)
    except:
        return False
