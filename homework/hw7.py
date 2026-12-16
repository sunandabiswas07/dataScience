def print_kwargs(**kwargs):
    for key, value in kwargs.items():
        print(f"{key}: {value}")

print_kwargs(name="Nandu", aura='+999', age=19)
print_kwargs(name="Ansh", aura= '+1000000000', age=17)