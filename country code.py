country_code = {
    'Pakistan': '+92',
    'China': '+86',
    'Turkey': '+90'
}

print("\n Country code for Pakistan is :")

print(country_code.get('Pakistan', 'Not Found'))

print("\n Country code for Newzeland is :")
print(country_code.get('Newzeland', 'Not Found'))