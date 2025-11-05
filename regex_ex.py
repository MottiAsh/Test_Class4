import re

#############################################################################################################
list_phone = ["054-1234567", "054-1234567", "054 1234567", "054-123-4567" , "08-1234567", "08 - 1234567", "+972-541234567",
              "+972541234567", "00972541234567", "+972-54-1234567"]


def normalaize_phone(phone):
    #remove spaces and dashes
    clean = re.sub(r'\s|\-', '', phone)
     # step2: normalaize to start with +972
    if clean.startswith('00972'):
        clean = '+972' + clean[5:]
    elif clean.startswith('0'):
        clean = '+972' + clean[1:]
    elif clean.startswith('+972'):
        pass # already ok
    else:
        return 'Invalid Format'
#     # step : Match and format as +972-xx-xxxxxxx
#     match = re.match(r'^\+972(\d{1,2})(\d{7})$', clean)
#     if match:
#         return f'+972-{match.group(1)}-{match.group(2)}'
#     else:
#         return 'Invalid Format'
    return clean
# phone = "+972-54-1234567"
# new_phone = normalaize_phone(phone)
# print(new_phone) 
for phone in list_phone:
    print(f'{phone} -> {normalaize_phone(phone)}')

######################################################################################
# דרך אחרת של מישהו מהכיתה  
# tnumbers = [num_1, num_2, num_3, num_4, num_5, num_6, num_7, num_8, num_9]
# result = []
# import re

# pattern1 = '\D' #non digit 
# pattern2 = r'^972'
# pattern3 = r'^00972'
# replace = ''

# for num in tnumbers:
#     n= re.sub(pattern1, replace, num)
#     #print(n)
#     n = re.sub(pattern2, '0', n)
#     #print(n)
#     n = re.sub(pattern3, '0', n)
#     #print(n)
    
#     #formatting 
#     if len(n) < 10:
#         n = f"{n[:2]}-{n[2:]}"
#     else:
#         n = f"{n[:3]}-{n[3:]}"
    
#     result.append(n)
    
# print(result)
#########################################################################################
