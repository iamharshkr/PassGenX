import itertools


def case_variations(word):
    """Generate multiple case variations"""
    variations = set()
    variations.add(word.lower())
    variations.add(word.upper())
    variations.add(word.capitalize())

    mixed = ''.join(
        c.upper() if i % 2 == 0 else c.lower()
        for i, c in enumerate(word)
    )
    variations.add(mixed)

    return variations


def reverse_word(word):
    return word[::-1]


def extract_dob_variants(dob):
    """Extract useful DOB combinations"""
    dob = dob.replace("-", "").replace("/", "")
    variants = set()

    if len(dob) == 8:
        dd = dob[:2]
        mm = dob[2:4]
        yyyy = dob[4:]
        yy = yyyy[2:]

        variants.update([
            dd, mm, yyyy, yy,
            dd + mm,
            dd + yyyy,
            mm + yyyy
        ])

    return variants


def expand_words(words):
    """Apply case + reverse variations"""
    expanded = set()
    for word in words:
        for cv in case_variations(word):
            expanded.add(cv)
            expanded.add(reverse_word(cv))
    return expanded


def generate_passwords(names, data, phone_first4, phone_last4, special_chars):
    passwords = set()

    expanded_names = expand_words(names)
    expanded_data = expand_words(data)

    # Basic combinations
    for a, b in itertools.permutations(expanded_data, 2):
        passwords.add(a + b)
        passwords.add(b + a)
        for sp in special_chars:
            passwords.add(a + sp + b)
            passwords.add(b + sp + a)

    # Name + phone patterns
    for name in expanded_names:
        for sp in special_chars:
            passwords.add(f"{name}{sp}{phone_first4}")
            passwords.add(f"{name}{sp}{phone_last4}")

    # Single patterns
    for item in expanded_data:
        passwords.add(item)
        for sp in special_chars:
            passwords.add(item + sp)
            passwords.add(sp + item)

    return passwords


def main():
    print("=== Advanced Custom Password Generator ===")

    first_name = input("First Name: ").strip()
    nick_name = input("Nick Name: ").strip()
    last_name = input("Last Name: ").strip()
    phone = input("Phone Number: ").strip()
    partner_name = input("Partner Name: ").strip()
    partner_nick = input("Partner Nick Name: ").strip()
    dob = input("Your DOB (DDMMYYYY): ").strip()
    partner_dob = input("Partner DOB (DDMMYYYY): ").strip()
    vehicle_number = input("Vehicle Number: ").strip()
    child_name = input("Child Name: ").strip()
    child_dob = input("Child DOB (DDMMYYYY): ").strip()
    special_chars = input("Special characters (e.g. @#$): ").strip()

    phone_first4 = phone[:4]
    phone_last4 = phone[-4:]

    names = [
        first_name,
        nick_name,
        last_name,
        partner_name,
        partner_nick,
        child_name
    ]

    data = [
        first_name,
        nick_name,
        last_name,
        partner_name,
        partner_nick,
        child_name,
        vehicle_number,
        phone_first4,
        phone_last4
    ]

    data.extend(extract_dob_variants(dob))
    data.extend(extract_dob_variants(partner_dob))
    data.extend(extract_dob_variants(child_dob))

    passwords = generate_passwords(
        names=names,
        data=data,
        phone_first4=phone_first4,
        phone_last4=phone_last4,
        special_chars=special_chars
    )

    filename = f"{first_name.lower()}_passwords.txt"
    with open(filename, "w") as f:
        for pwd in sorted(passwords):
            f.write(pwd + "\n")

    print("\n✅ Password generation completed successfully!")
    print(f"📁 Output file: {filename}")
    print(f"🔐 Total passwords generated: {len(passwords)}")


if __name__ == "__main__":
    main()
