# Ten program sprawdza, czy użytkownik posiada wszystkie wymagane uprawnienia (czy wymagane są podzbiorem posiadanych).

required_permissions = {"read", "write", "execute"}
user_permissions = {"read", "write"}

has_permissions = required_permissions.issubset(user_permissions)

print(has_permissions)