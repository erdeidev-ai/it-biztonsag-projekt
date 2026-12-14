import secrets
import string

DEFAULT_LENGTH = 12


def build_charset(
    use_lower: bool = True,
    use_upper: bool = True,
    use_digits: bool = True,
    use_special: bool = True,
) -> str:
    """Összeállítja a kiválasztott karakterkészletek alapján használható karakterláncot."""
    charset = ""
    if use_lower:
        charset += string.ascii_lowercase
    if use_upper:
        charset += string.ascii_uppercase
    if use_digits:
        charset += string.digits
    if use_special:
        charset += string.punctuation
    return charset


def generate_password(
    length: int = DEFAULT_LENGTH,
    use_lower: bool = True,
    use_upper: bool = True,
    use_digits: bool = True,
    use_special: bool = True,
) -> str:
    """Kriptográfiailag biztonságos jelszót generál a secrets modul segítségével."""
    if not isinstance(length, int) or isinstance(length, bool) or length < 1:
        raise ValueError("A jelszó hosszának legalább 1-nek kell lennie.")

    charset = build_charset(use_lower, use_upper, use_digits, use_special)
    if not charset:
        raise ValueError("Legalább egy karakterkészletet ki kell választani.")

    return "".join(secrets.choice(charset) for _ in range(length))


def parse_yes_no(prompt: str, default: bool = True) -> bool:
    """Igaz/hamis választ kér be, üres bemenet esetén az alapértelmezést adja vissza."""
    hint = "I/n" if default else "i/N"
    raw = input(f"{prompt} ({hint}): ").strip().lower()
    if not raw:
        return default
    if raw in {"i", "igen", "y", "yes", "1"}:
        return True
    if raw in {"n", "nem", "no", "0"}:
        return False
    print("Érvénytelen válasz, az alapértelmezett érték lesz használva.")
    return default


def prompt_length(default: int = DEFAULT_LENGTH) -> int:
    """Bekéri a kívánt jelszóhosszt; üres bemenetnél az alapértelmezett értéket használja."""
    raw = input(f"Jelszó hossza [alapértelmezett: {default}]: ").strip()
    if not raw:
        return default
    try:
        value = int(raw)
        if value < 4:
            print("Legalább 4 karakteres hossz ajánlott; 4-re állítva.")
            return 4
        return value
    except ValueError:
        print(f"Nem érvényes szám; az alapértelmezett ({default}) lesz használva.")
        return default


def main() -> None:
    print("=== Biztonságos jelszógenerátor (secrets) ===")
    length = prompt_length(DEFAULT_LENGTH)
    use_lower = parse_yes_no("Kisbetűk (a-z)", True)
    use_upper = parse_yes_no("Nagybetűk (A-Z)", True)
    use_digits = parse_yes_no("Számok (0-9)", True)
    use_special = parse_yes_no("Különleges karakterek", True)

    try:
        password = generate_password(
            length=length,
            use_lower=use_lower,
            use_upper=use_upper,
            use_digits=use_digits,
            use_special=use_special,
        )
        print(f"\nGenerált jelszó: {password}")
    except ValueError as exc:
        print(f"Hiba: {exc}")


if __name__ == "__main__":
    main()
