SPCMcountry_code = {'India' : '0091',
                    'United States' : '001',
                    'United Kingdom' : '0044',
                    'Australia' : '0061',}

#search dictionary for country code
print("Country code for India -")
print(SPCMcountry_code.get('India', 'Not found'))

#search dictionary for country code
print("Country code for United States -")
print(SPCMcountry_code.get('United States', 'Not found'))