from pprint import pprint

# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re


def format_phone(phone):
    ext_match = re.search(r"доб\.?\s*\(?(\d+)\)?", phone, re.IGNORECASE)
    ext = ext_match.group(1) if ext_match else ""
    digits = re.sub(r"\D", "", phone)
    if ext:
        digits = digits[: -len(ext)]
    if digits.startswith("8"):
        digits = "7" + digits[1:]
    if len(digits) == 10:
        digits = "7" + digits

    if len(digits) != 11 or not digits.startswith("7"):
        return ""

    formatted = f"+7({digits[1:4]}){digits[4:7]}-{digits[7:9]}-{digits[9:11]}"

    if ext:
        formatted += f" доб.{ext}"

    return formatted


with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)
contacts_list_fixed = []
contacts_list_fixed.append(contacts_list[0])
for item in range(1, len(contacts_list)):
    lastname = contacts_list[item][0].split(" ")
    firstname = contacts_list[item][1].split(" ")
    if len(lastname) == 3:
        contacts_list[item][0] = lastname[0]
        contacts_list[item][1] = lastname[1]
        contacts_list[item][2] = lastname[2]
    if len(lastname) == 2:
        contacts_list[item][0] = lastname[0]
        contacts_list[item][1] = lastname[1]
    if len(firstname) == 2:
        contacts_list[item][1] = firstname[0]
        contacts_list[item][2] = firstname[1]
    contacts_list[item][-2] = format_phone(contacts_list[item][-2])
    contacts_list_fixed.append(contacts_list[item])

header = contacts_list_fixed[0]
rows = contacts_list_fixed[1:]

merged = {}


def join_unique_strings(a, b):
    if a == "":
        return b
    if b == "":
        return a
    a_parts = a.split("; ")
    b_parts = b.split("; ")
    for part in b_parts:
        if part not in a_parts:
            a_parts.append(part)
    return "; ".join(a_parts)


for row in rows:
    last = row[0]
    first = row[1]

    key = last + " " + first

    if key not in merged:
        merged[key] = row
    else:
        if len(row[3]) > len(merged[key][3]):
            merged[key][3] = row[3]

        for i in range(4, 7):
            merged[key][i] = join_unique_strings(merged[key][i], row[i])

result = [header]
for k in merged:
    result.append(merged[k])

with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=",")
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(result)
