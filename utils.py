def capitalize(text: str):
    """Pārveido pirmo burtu par lielo.

    Args:
        text (str): Teksts.
    Returns:
        str: Teksts are lielo sākumburtu
    Example:
        capitalize("hello") -> "Hello"
    """
    if not isinstance(text, str):
        raise ValueError("Ievadei jābūt virknei (str)")
    return text.capitalize()
def truncate(text: str, max_len: int = 20):
    """Apgriež tekstu līdz noteiktam garumam un pievieno klāt ...
    
    Args:
        text(str): teksts.
        max_len(int): Maksimālais garums
    Returns:
        str: Saīsināts teksts.
    Example: "Sveiki! Mani sauc Jānis." -> "Sveiki! Mani sauc Jā..."
    """
    if not isinstance(text, str):
        raise ValueError("Parametram 'text' jābūt string tipa.")
    if not isinstance(max_len, int) or max_len < 0:
        raise ValueError("Parametram 'max_len' jābūt pozitīvam veselam skaitlim.")
    if len(text) <= max_len:
        return text
    return text[:max_len] + "..."
def word_count(text: str):
    """Saskaita vārdus tekstā
    
    Args:
        text(str): Teksts.
    Returns:
        Int: Vārdu skaits
    Example: "Sveiki! Mani sauc Jānis." -> 4
    """
    if not isinstance(text, str):
        raise ValueError("Funkcijai word_count ir jāsaņem teksts (string).")
    return len(text.split())
def clamp(num: float, low: float = 0, high: float = 100):
    """Ierobežo skaitli noteiktā diapazonā
    
    args:
        num: skaitlis.
        low: apakšējā robeža.
        high: augšējā robeža.
    Returns:
        Float: Skaitli diapazonā [low, high].
    Example: clamp(20, 0, 100) -> 20, clamp(-40, 0, 100) -> 0
    """
    if not all(isinstance(x, (int, float)) for x in [num, low, high]):
        raise ValueError("Visiem parametriem jābūt skaitļiem.")
    if low > high:
        raise ValueError("(low) nevar būt lielāks par(high).")
    return max(low, min(num, high))
def is_prime(num: int):
    """Pārbauda vai skaitlis ir pirmskaitlis.
    
    Args:
        num(int): Skaitlis.
    Returns:
        bool: true, ja ir pirmskaitlis, savādāk false.
    Example:
        is_prime(7) -> True
        is_prime(4) -> False
    """
    if not isinstance(num, int):
        raise ValueError("'num' jābūt veselam skaitlim")
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
def factorial(n: int) -> int:
    """Aprēķina skaitļa n faktoriālu.
    
    Args:
        n (int): Vesels skaitlis
    Returns:
        Int: Faktoriāla vērtību
    Example:
        factorial(5) -> 120
    """
    if not isinstance(n, int):
        raise ValueError("Ievadi veselu skaitli.")
    if n < 0:
        raise ValueError("Faktoriālu nevar aprēķināt negatīvam skaitlim.")
    rezultats = 1
    for i in range(1, n + 1):
        rezultats *= 1
    return rezultats
def total(numbers: list):
    """Aprēķina saraksta summmu
    
    Args:
        numbers(list): Skaitļu (int vai float) saraksts.
    Returns:
        Float/int: Summa
    Example:
        total([1, 3, 5]) -> 9
    """
    if not isinstance(numbers, list):
        raise ValueError("Parametram 'numbers' jābūt sarakstam (list).")
    summa = 0
    for n in numbers:
        if not isinstance(n, (int, float)):
            raise ValueError(f"Saraksta elements {n} nav skaitlis.")
        summa += n
    return summa
def average(numbers: list) -> float:
    """ Aprēķina vidējo vērtību
    
    Args:
        Numbers(list): Skaitļu (int vai float) saraksts.
    Returns:
        float: vidējā vērtība
    Example:
        average([10, 20, 30, 40]) -> 25
    """
    if not isinstance(numbers, list):
        raise ValueError("Parametram 'numbers' jābūt saraksta (list) tipa.")
    if not numbers:
        return 0.0
    return total(numbers) / len(numbers)
if __name__ == "__main__":
    t = "week 3 homework"
    print(f"Capitalize: {capitalize(t)}")
    print(f"Truncate(3): {truncate(t, 8)}")
    print(f"Vārdu skaits: {word_count(t)}")
    print(f"Clamp 200 (0-200): {clamp(200)}")
    print(f"Vai 23 ir pirmskaitlis? {is_prime(23)}")
    print(f"7 faktoriāls: {factorial(7)}")
    s = [20, 30, 50, 60, 80]
    print(f"Saraksta {s} summa: {total(s)}")
    print(f"Saraksta vidējais: {average(s)}")
    
