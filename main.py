import argparse
from string import ascii_uppercase, digits


SYMBOLS = ascii_uppercase + digits
CODES = (
    ".- -... -.-. -.. . ..-. --. .... .. .--- -.- .-.. -- -. --- "
    ".--. --.- .-. ... - ..- ...- .-- -..- -.-- --.. "
    "----- .---- ..--- ...-- ....- ..... -.... --... ---.. ----."
)
TO_MORSE = dict(zip(SYMBOLS, CODES.split(), strict=True))
FROM_MORSE = {code: symbol for symbol, code in TO_MORSE.items()}


def encode(message: str) -> str:
    words = []
    for word in message.split():
        codes = []
        for character in word:
            symbol = character.upper()
            if not character.isascii() or symbol not in TO_MORSE:
                raise ValueError(f"Неподдерживаемый символ: {character!r}")
            codes.append(TO_MORSE[symbol])
        words.append(" ".join(codes))
    return " / ".join(words)


def decode(message: str) -> str:
    words = []
    for word in message.split("/"):
        letters = []
        for code in word.split():
            if code not in FROM_MORSE:
                raise ValueError(f"Неизвестный код: {code!r}")
            letters.append(FROM_MORSE[code])
        if not letters:
            raise ValueError("Между разделителями должно быть хотя бы одно слово.")
        words.append("".join(letters))
    return " ".join(words)


def main() -> None:
    parser = argparse.ArgumentParser(description="Перевод латинских букв и цифр в азбуку Морзе и обратно.")
    parser.add_argument("mode", choices=("encode", "decode"))
    parser.add_argument("message")
    args = parser.parse_args()
    if not args.message.strip():
        parser.error("Введите сообщение.")
    try:
        result = encode(args.message) if args.mode == "encode" else decode(args.message)
    except ValueError as error:
        parser.error(str(error))
    print(result)


if __name__ == "__main__":
    main()
