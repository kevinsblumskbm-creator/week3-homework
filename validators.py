def is_email(text: str) -> bool:
    """Pārbauda, vai teksts ir e-pasts
    
    Args:
        text(str): E-pasta adrese
    Returns:
        bool: True, ja derīgs, savādāk false.
    Example:
        is_email("python@gmail.com) -> True
        is_email("python.epasts.lv) -> False
    """
    if not isinstance(text, str) or "@" not in text:
        return False
    parts = text.split("@")
    if len(parts[0]) > 0 and "." in parts [-1]:
        return True
    return False
def is_phone_number(text: str) -> bool:
    """Pārbauda tālruņa numura formātu
    
    Args: 
        text(Str): Numurs
    Returns:
        bool: True, ja ir +371 un 8 numuru
    Example:
        is_phone_number("+371 29321034") -> True
        is_phone_number("203123") -> False
    """
    if not isinstance(text, str): return False
    parts = text.split()
    if len(parts) == 2 and parts[0] == "+371" and len(parts[1]) == 8 and parts[1].isdigit():
        return True
    return False
def is_valid_age(age: int) -> bool:
    """Pārbauda vai vecums ir diapazonā
    
    Args:
        age(int): Vecums.
    Returns:
        bool: True, ja vecums ir diapazonā
    Example: 
        is_valid_age(20) -> True
        is_valid_age(300) -> False
    """
    if not isinstance(age, int): return False
    return 0 <= age <= 150
def is_strong_password(text: str) -> bool:
    """Pārbauda, vai parole ir vismaz 8 simbolus gara un satur gan ciparus, gan burtus.
    
    Args:  
        text(str): parole
    Returns:
        bool: True, ja parole stipra
    Example:
        is_strong_password("Maiznīca931") -> True
        is_strong_password("maize") -> False
    """
    if not isinstance(text, str) or len(text) < 8:
        return False
    has_alpha = any(c.isalpha() for c in text)
    has_digit = any(c.isdigit() for c in text)
    return has_alpha and has_digit
def is_valid_date(text: str) -> bool:
    """Pārbauda datuma formātu
    
    Args:
        text(str): datums
    Returns:
        bool: True, ja formāts derīgs.
    Example:
        is_valid_date("2024-05-20") -> True
        is_valid_date("14-04-2021") -> False
    """
    if not isinstance(text, str): return False
    parts = text.split("-")
    if len(parts) == 3 and len(parts[0]) == 4 and len(parts[1]) == 2 and len(parts[2]) == 2:
        return all(p.isdigit() for p in parts)
    return False
print(f"is_email('lieneplavina.com') -> {is_email('lieneplavina.com')}")
print(f"is_email(lieneplavina@yahoo.com) -> {is_email('lieneplavina@yahoo.com')}")
print(f"is_email(sunsunkakislv) -> {is_email('sunsunkakislv')}")
print(f"is_phone_number(123456789) -> {is_phone_number(123456789)}")
print(f"is_phone_number(+371 23918340) -> {is_phone_number('+371 23918340')}")
print(f"is_phone_number(+371 4213) -> {is_phone_number('+371 4213')}")
print(f"is_valid_age(43) -> {is_valid_age('43')}")
print(f"is_valid_age(-71) -> {is_valid_age('-71')}")
print(f"is_valid_age(400) -> {is_valid_age('400')}")
print(f"is_strong_password(a123) -> {is_strong_password('a123')}")
print(f"is_strong_password(gramatasforsas3012) -> {is_strong_password('gramatasforsas3012')}")
print(f"is_strong_password(cau) -> {is_strong_password('cau')}")
print(f"is_valid_date(22-03-2025) -> {is_valid_date('22-03-2025')}")
print(f"is_valid_date(2025-03-22) -> {is_valid_date('2025-03-22')}")
print(f"is_valid_date(adf-dasd-gf) -> {is_valid_date('adf-dasd-gf')}")
   