import json

print("start code ...")

# 1. Загружаем JSON
with open("dump.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# 2. Ввод кода
code = input("Введите номер квалификации: ").strip()

# 3. Разделяем по типам
specialties_by_code = {}
specialties_by_pk = {}
skills = []

for item in data:
    model = item.get("model")
    fields = item.get("fields", {})
    if model == "data.specialty":
        fields = dict(fields)
        fields["pk"] = item.get("pk")
        specialties_by_code[fields["code"]] = fields
        specialties_by_pk[fields["pk"]] = fields
    elif model == "data.skill":
        fields = dict(fields)
        fields["pk"] = item.get("pk")
        skills.append(fields)

# 4. Поиск
found_specialty = None
found_skill = None  # одна квалификация

# Если пользователь ввёл код специальности
if code in specialties_by_code:
    found_specialty = specialties_by_code[code]
    sp_pk = found_specialty["pk"]

    # ищем квалификации, где specialty == pk специальности
    # берём только первую (родительскую)
    related_skills = [sk for sk in skills if sk.get("specialty") == sp_pk]
    if related_skills:
        # если есть несколько, берём самую «верхнюю» по коду — с минимальным окончанием
        related_skills.sort(key=lambda s: s.get("code", ""))
        found_skill = related_skills[0]

# Если пользователь ввёл код квалификации
else:
    for sk in skills:
        if sk.get("code") == code:
            found_skill = sk
            found_specialty = specialties_by_pk.get(sk.get("specialty"))
            break

# 5. Вывод в нужном формате
if found_specialty:
    print("=============== Найдено ===============")
    c_type = found_specialty.get("c_type") or ""
    print(f'{found_specialty["code"]} >> Специальность "{found_specialty.get("title", "")}", {c_type}')
    if found_skill:
        print(f'{found_skill.get("code", "")} >> Квалификация "{found_skill.get("title", "")}"')
else:
    print("=============== Не найдено ===============")

print("end code ...")