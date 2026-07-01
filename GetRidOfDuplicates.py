student = {
    "id1" : {"Name" : "Sara", "Class" : "V", "Subject" : "English, Math, Science"},
    "id2" : {"Name" : "David", "Class" : "V", "Subject" : "English, Math, Science"},
    "id3" : {"Name" : "Sara", "Class" : "V", "Subject" : "English, Math, Science"},
    "id4" : {"Name" : "Surya", "Class" : "V", "Subject" : "English, Math, Science"}
}

result = {}
seen_keys = []

for studentid, details in student.items():
    uniquekey = (details["Name"], details["Class"], details["Subject"])
    if uniquekey not in seen_keys:
        seen_keys.append(uniquekey)
        result[studentid] = details

for k, v in result.items():
    print(k, ":", v)