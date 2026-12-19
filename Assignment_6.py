with open("contacts_raw.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line)

records = []
with open("contacts_raw.txt", "r", encoding="utf-8") as f:
    for line in f:
        line=line.strip()
        parts=line.split(";")
        print(parts)
        name = parts[0]
        phone = parts[1]
        email = parts[2]
        name=" ".join(name.split())
        name=name.title()
        
        phone=phone.replace(" ","")
        if phone.startswith("+20"):
            phone="0"+phone[3:]

        email=email.strip()
        records.append((name, phone, email))


valid_count = 0
rejected_count = 0
with open("contacts_clean.txt", "w", encoding="utf-8") as clean_file, \
    open("rejected.txt", "w", encoding="utf-8") as rejected_file:

    for name, phone, email in records:
        reasons=[]
        if len(phone)!=11:
            reasons.append("Invalid phone number length")
        if not phone.isdigit():
            reasons.append("Phone number contains non-digit characters")
        if not phone.startswith(("010","011","012","015")):
            reasons.append("Invalid phone number prefix")
        if email.count("@")!=1:
            reasons.append("Invalid email address")
        if not email.endswith((".com",".eg")):
            reasons.append("Invalid email extension")

        if len(reasons)==0:
            clean_file.write(f"{name}, {phone} , {email} \n")
            valid_count+=1
        else:
            rejected_file.write(f"{name} , {phone} , {email} , {" ".join(reasons) }\n")
            rejected_count+=1

total = len(records)
print(f"Total: {total} | Valid: {valid_count} | Rejected: {rejected_count}")