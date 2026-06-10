from faker import Faker

fake = Faker("en-GB")
# print(fake.last_name())
surnames = [fake.last_name() for _ in range(300)]

for surname in surnames:
    with open(f"target_directory/originals/{surname}", "w") as f:
        f.write(f"{fake.first_name()}, {surname}\n")
        f.write(f"{fake.address()}")
        
for surname in surnames:
    with open("target_directory/allowlist", "w") as f:
        f.write("\n".join(surnames))