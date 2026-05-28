
# підключення до Amazon Bedrock👩🏿‍🦲
try:
    import boto3
except ImportError:
    boto3 = None


# розпізнавання запиту
def rozpoznatyZapyt(text):
    textMal = text.lower()

    if "помилка" in textMal or "error" in textMal or "exception" in textMal:
        return "помилка в програмі"

    if "дякую" in textMal or "класно" in textMal or "позитив" in textMal:
        return "позитивний запит"

    if "як" in textMal or "що" in textMal or "чому" in textMal:
        return "звичайне питання"

    return "невідомий запит"


# в.з Bedrock
def zapytDoBedrock(text):
    if boto3 is None:
        return "Бібліотека boto3 не встановлена. Треба встановити її командою pip install boto3."

    try:
        client = boto3.client("bedrock-runtime", region_name="us-east-1")

        prompt = "У програмі сталася помилка. Дай просту пораду українською мовою як це виправити: " + text

        response = client.converse(
            modelId="amazon.nova-lite-v1:0",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "text": prompt
                        }
                    ]
                }
            ]
        )

        result = response["output"]["message"]["content"][0]["text"]
        return result

    except Exception as e:
        return "Bedrock не відповів. Можливо нема aws ключів або доступу. Помилка: " + str(e)


# тестові запити
zapyty = [
    "У програмі сталася помилка IndexError list index out of range",
    "Як зробити графік в python?",
    "Дякую, все класно, усім позитивчику"
]


# о.з
for text in zapyty:
    typ = rozpoznatyZapyt(text)

    print("Запит:")
    print(text)
    print("Тип запиту:")
    print(typ)

    if typ == "помилка в програмі":
        porada = zapytDoBedrock(text)
        print("Порада від Bedrock:")
        print(porada)

    print("--------------------")
